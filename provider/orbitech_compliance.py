from typing import Any

import requests
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

BALANCE_URL = "https://api.orbitechllc.com/v1/billing/balance"


class OrbitechComplianceProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("Orbitech API key is required.")
        try:
            resp = requests.get(
                BALANCE_URL,
                headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"},
                timeout=20,
            )
        except requests.RequestException as exc:
            raise ToolProviderCredentialValidationError(
                f"Could not reach the Orbitech API to check the key: {type(exc).__name__}."
            ) from exc
        if resp.status_code in (401, 402, 403):
            raise ToolProviderCredentialValidationError(
                "Orbitech did not accept this API key (invalid, revoked, or no paid credits). Check the orb_live_ key."
            )
        if resp.status_code >= 400:
            raise ToolProviderCredentialValidationError(
                f"Orbitech API key check failed with HTTP {resp.status_code}."
            )
