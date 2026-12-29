from typing import Any

from tools.orbitech_client import OrbitechError, OrbitechTool, require, text


class ClearScreenTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        entity_type = text(p, "entity_type") or "entity"
        body: dict[str, Any] = {"entity_type": entity_type}
        name = text(p, "name")
        crypto = text(p, "crypto_address")
        if entity_type == "crypto" and not crypto and name:
            crypto, name = name, ""
        if name:
            body["name"] = name
        if crypto:
            body["crypto_address"] = crypto
        for field in ("country", "npi", "uei", "cage"):
            value = text(p, field)
            if value:
                body[field] = value
        if not any(k in body for k in ("name", "crypto_address", "npi", "uei", "cage")):
            raise OrbitechError("Provide a name, crypto wallet address, NPI, UEI, or CAGE code to screen.")
        if text(p, "min_score"):
            try:
                score = float(text(p, "min_score"))
            except ValueError as exc:
                raise OrbitechError("Minimum match score must be a number between 0 and 1.") from exc
            if not 0 <= score <= 1:
                raise OrbitechError("Minimum match score must be between 0 and 1.")
            body["min_score"] = score
        return "POST", "/v1/clear-screen/screen", body


class InvoiceVerifyTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        body: dict[str, Any] = {"xml": require(p, "xml", "Invoice XML")}
        profile = text(p, "profile")
        if profile and profile != "auto":
            body["profile"] = profile
        return "POST", "/v1/invoice-verify/validate", body


class RailParseTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        return "POST", "/v1/rail-parse/parse", {"content": require(p, "content", "Bank file content")}


class X12ForgeTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        return "POST", "/v1/x12-forge/validate", {"edi": require(p, "edi", "ANSI X12 EDI content")}


class EntityProofTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        body: dict[str, Any] = {}
        for field in ("query", "vat_number", "lei", "siren", "uk_company_number", "country"):
            value = text(p, field)
            if value:
                body[field] = value
        if not any(k in body for k in ("query", "vat_number", "lei", "siren", "uk_company_number")):
            raise OrbitechError("Provide at least one of: entity name, EU VAT number, LEI, SIREN/SIRET, or UK company number.")
        return "POST", "/v1/entity-proof/verify-entity", body


class EdgarPulseTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        body: dict[str, Any] = {
            "identifier": require(p, "identifier", "Ticker or SEC CIK"),
            "period": text(p, "period") or "annual",
        }
        if body["period"] not in ("annual", "quarterly"):
            raise OrbitechError("Period must be annual or quarterly.")
        raw_limit = p.get("limit")
        if raw_limit not in (None, ""):
            try:
                limit = int(float(raw_limit))
            except (TypeError, ValueError) as exc:
                raise OrbitechError("Limit must be a whole number.") from exc
            if limit < 1:
                raise OrbitechError("Limit must be at least 1.")
            body["limit"] = limit
        return "POST", "/v1/edgar-pulse/financials", body


def _bool(value: Any, default: bool) -> bool:
    if value is None or value == "":
        return default
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in ("true", "1", "yes")


class SbomShieldTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        body: dict[str, Any] = {"sbom": require(p, "sbom", "SBOM JSON content")}
        fmt = text(p, "format")
        if fmt:
            body["format"] = fmt
        body["skipCveLookup"] = _bool(p.get("skip_cve_lookup"), False)
        return "POST", "/v1/sbom-shield/audit", body


class DomainPostureTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        domain = require(p, "domain", "Vendor domain")
        if "://" in domain or "/" in domain:
            raise OrbitechError("Enter a bare domain name such as example.com, without a scheme or path.")
        return "POST", "/v1/domain-posture/assess", {
            "domain": domain,
            "includeSecurityTxt": _bool(p.get("include_security_txt"), True),
        }


class BalanceTool(OrbitechTool):
    def build(self, p: dict[str, Any]):
        return "GET", "/v1/billing/balance", None
