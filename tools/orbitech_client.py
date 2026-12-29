"""Shared HTTP client for the Orbitech API (https://api.orbitechllc.com)."""

from collections.abc import Generator
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

BASE_URL = "https://api.orbitechllc.com"
TIMEOUT_SECONDS = 60
USER_AGENT = "dify-orbitech-compliance/0.0.1"


class OrbitechError(Exception):
    """Raised with a user-facing message that never contains the API key."""


def _api_key(tool: Tool) -> str:
    key = str((tool.runtime.credentials or {}).get("api_key") or "").strip()
    if not key:
        raise OrbitechError("Orbitech API key is missing. Add your orb_live_ API key in the plugin credentials.")
    return key


def _error_message(status: int, payload: Any) -> str:
    detail = ""
    if isinstance(payload, dict):
        detail = str(payload.get("message") or payload.get("error") or "")
    if status == 401:
        return "Orbitech rejected the API key (HTTP 401). Check that the orb_live_ key is correct and not revoked."
    if status == 402:
        return "Orbitech did not accept the API key or the key has no remaining credits (HTTP 402). " + detail
    if status == 429:
        return "Orbitech rate limit reached (HTTP 429). Retry later. " + detail
    return f"Orbitech API returned HTTP {status}. {detail}".strip()


def call_api(tool: Tool, method: str, path: str, body: dict[str, Any] | None = None) -> Any:
    headers = {
        "Authorization": f"Bearer {_api_key(tool)}",
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    try:
        resp = requests.request(
            method,
            BASE_URL + path,
            json=body,
            headers=headers,
            timeout=TIMEOUT_SECONDS,
        )
    except requests.Timeout as exc:
        raise OrbitechError(f"Orbitech API request timed out after {TIMEOUT_SECONDS} seconds.") from exc
    except requests.RequestException as exc:
        raise OrbitechError(f"Could not reach the Orbitech API: {type(exc).__name__}.") from exc

    try:
        payload = resp.json()
    except ValueError:
        payload = None

    if resp.status_code >= 400:
        raise OrbitechError(_error_message(resp.status_code, payload))
    if payload is None:
        raise OrbitechError("Orbitech API returned a response that is not JSON.")
    return payload


def text(params: dict[str, Any], name: str) -> str:
    value = params.get(name)
    return "" if value is None else str(value).strip()


def require(params: dict[str, Any], name: str, label: str) -> str:
    value = text(params, name)
    if not value:
        raise OrbitechError(f"{label} is required.")
    return value


class OrbitechTool(Tool):
    """Base class: subclasses implement build(params) -> (method, path, body)."""

    def build(self, params: dict[str, Any]) -> tuple[str, str, dict[str, Any] | None]:
        raise NotImplementedError

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        try:
            method, path, body = self.build(tool_parameters or {})
            result = call_api(self, method, path, body)
        except OrbitechError as exc:
            yield self.create_json_message({"ok": False, "error": str(exc)})
            yield self.create_text_message(f"Error: {exc}")
            return
        yield self.create_json_message(result if isinstance(result, dict) else {"result": result})
