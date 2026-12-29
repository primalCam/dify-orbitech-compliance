# Orbitech Compliance & Data

A Dify tool plugin that gives workflows, chatflows and agents access to eight Orbitech compliance and data APIs through one Orbitech API key. All calls go to `https://api.orbitechllc.com`.

## What agents use it for

- **Vendor and supplier approval:** verify that a business exists (EntityProof, by name, EU VAT number, LEI, SIREN/SIRET or UK Companies House number), screen it against sanctions and exclusion lists (ClearScreen), and check its domain's email authentication (SPF, DKIM, DMARC), DNSSEC, TLS and security headers (DomainPosture).
- **Invoice checks:** validate e-invoice XML, including UBL 2.1, Peppol BIS 3.0, XRechnung 3.0 and Factur-X (InvoiceVerify), and screen the supplier name (ClearScreen).
- **Bank files and bank statements:** turn NACHA ACH, BAI2, SWIFT MT940 or ISO 20022 files, including camt.053 statements, into JSON (RailParse).
- **EDI checks:** validate ANSI X12 interchanges with SNIP Levels 1-4 (X12Forge).
- **Company financials:** pull normalized SEC EDGAR XBRL financials and SEC filings data by ticker or CIK (EdgarPulse).
- **Software supply chain:** audit a CycloneDX or SPDX SBOM for NTIA and EU CRA elements, license policy and known vulnerabilities from OSV (SbomShield).

Installing the plugin is free. Running checks needs an Orbitech `orb_live_` API key with prepaid credits.

| Tool | What it does | Endpoint |
|---|---|---|
| ClearScreen: Sanctions Screening | Screens a person, company, vessel, aircraft or crypto wallet against 7 official lists (OFAC SDN and Consolidated, UN Security Council, UK FCDO/OFSI, US BIS/DDTC Consolidated Screening List, HHS OIG LEIE, SAM.gov exclusions) | `POST /v1/clear-screen/screen` |
| InvoiceVerify: E-Invoice Validation | Validates e-invoice XML (UBL 2.1, Peppol BIS 3.0, XRechnung 3.0, Factur-X) | `POST /v1/invoice-verify/validate` |
| RailParse: Bank File Parsing | Parses NACHA ACH, BAI2, SWIFT MT940 or ISO 20022 files into JSON | `POST /v1/rail-parse/parse` |
| X12Forge: ANSI X12 EDI Validation | Runs SNIP Levels 1-4 validation on ANSI X12 EDI | `POST /v1/x12-forge/validate` |
| EntityProof: Business Verification | Verifies a business by name, EU VAT number, LEI, SIREN/SIRET or UK Companies House company number | `POST /v1/entity-proof/verify-entity` |
| EdgarPulse: SEC EDGAR Financials | Returns normalized SEC EDGAR XBRL financials by ticker or CIK | `POST /v1/edgar-pulse/financials` |
| SbomShield: SBOM Audit | Audits a CycloneDX or SPDX SBOM for NTIA and EU CRA elements, licenses and known vulnerabilities (CVEs) | `POST /v1/sbom-shield/audit` |
| DomainPosture: Vendor Domain Security | Passive security posture check of a domain: email authentication (SPF, DKIM, DMARC), DNS, TLS and headers | `POST /v1/domain-posture/assess` |
| Check Credit Balance | Shows remaining prepaid credits on the key | `GET /v1/billing/balance` |

## Requirements

- An Orbitech `orb_live_` API key. The Orbitech API is a paid service that uses prepaid credits; there is no free tier. Pricing and API docs: https://api.orbitechllc.com
- One key works across all eight tools. Credit packs are one-time purchases, and credits never expire:
  - Most tools: [Starter $29 for 1,000 checks](https://api.orbitechllc.com/buy/clear-screen/starter), [Pro $99 for 5,000](https://api.orbitechllc.com/buy/clear-screen/pro), [Scale $299 for 20,000](https://api.orbitechllc.com/buy/clear-screen/scale).
  - InvoiceVerify: [Starter $19 for 500 calls](https://api.orbitechllc.com/buy/invoice-verify/starter), [Growth $79 for 3,000](https://api.orbitechllc.com/buy/invoice-verify/growth), [Scale $249 for 15,000](https://api.orbitechllc.com/buy/invoice-verify/scale).
  - Your `orb_live_` API key is shown right after Stripe checkout.
- Outbound HTTPS access from Dify to `api.orbitechllc.com`.

## Setup

1. Install **Orbitech Compliance & Data** from the Dify Marketplace (or from the `.difypkg` file).
2. Open **Plugins**, select **Orbitech Compliance & Data**, and choose to authorize it (or add the tool in a workflow and set up authorization there).
3. Paste your `orb_live_` API key. Dify checks it with `GET https://api.orbitechllc.com/v1/billing/balance`.
4. Add the tools you need to a workflow, chatflow or agent.
5. Run **Check Credit Balance** once. It does not use credits and confirms the key works before your first paid check.

## Usage

Each tool returns the Orbitech API response as JSON.

**Example agent instructions (copy and adapt)**

Vendor approval agent:
```
You approve or flag new vendors. For each vendor, call EntityProof: Business Verification with the vendor's legal name or registration number, then ClearScreen: Sanctions Screening with the same name. If the vendor has a website, call DomainPosture: Vendor Domain Security with its bare domain, for example example.com. Reply with one line per check: verified or not found, sanctions decision (clear, review or match), and domain findings. If any check returns review or match, or a tool returns ok: false, say the vendor needs human review. Never invent a result.
```

Invoice check agent:
```
When the user provides e-invoice XML, call InvoiceVerify: E-Invoice Validation with the XML and leave Profile on auto-detect. If the invoice names a supplier, call ClearScreen: Sanctions Screening with the supplier name. Report whether the invoice passed validation, list each rule violation, and give the supplier's sanctions decision. If a tool returns ok: false, show its error message instead of guessing.
```

**Example: screen a company name with ClearScreen**

1. Add the **ClearScreen: Sanctions Screening** tool to a workflow.
2. Set **Name** to `Davita` and leave **Entity Type** as `Entity`.
3. Run the workflow. The tool calls `POST /v1/clear-screen/screen`.

The response includes `decision` (`clear`, `review` or `match`), `match_count`, the candidate `matches`, the versions of the lists used, and a signed audit receipt.

Screening and validation results are informational decision-support outputs, not legal or compliance advice. Review potential matches yourself.

If a required input is missing, the key is rejected, or credits run out, the tool returns a JSON object with `ok: false` and an `error` message, plus the same message as text.

## Terms and disclaimer

Use of this plugin and of the Orbitech API is governed by the [Orbitech Terms of Service](https://api.orbitechllc.com/terms) and the [Orbitech Privacy Policy](https://api.orbitechllc.com/privacy). The plugin's own code is provided under the MIT License.

Results are informational software outputs. They are not legal, tax, financial, medical or compliance advice, and they do not certify compliance with any law or standard. Sanctions and exclusion screening can produce false positives and can miss listed parties, so review potential matches against the official lists before acting. Do not send real patient data or protected health information; Orbitech does not offer a HIPAA business associate agreement.

## Privacy

See [PRIVACY.md](PRIVACY.md) and the [Orbitech Privacy Policy](https://api.orbitechllc.com/privacy). Inputs and the API key are sent to https://api.orbitechllc.com only. The Orbitech API processes request contents in memory and keeps limited records, such as per-call usage records and a short-lived cache of public business-registry lookups, as described there.

Do not send real patient data or protected health information (PHI) through any tool, including X12Forge; use synthetic or de-identified data for healthcare EDI.

## Source

Source repository: https://github.com/primalCam/dify-orbitech-compliance

## Support

Open an issue in the source repository, or email alphaglobalmedia@gmail.com.

## License

MIT
