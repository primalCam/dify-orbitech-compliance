# Privacy Policy: Orbitech Compliance & Data (Dify plugin)

This policy describes how the **Orbitech Compliance & Data** Dify plugin handles data. The plugin is published by Orbitech LLC.

## What the plugin sends

The plugin does not collect data on its own. When a workflow, chatflow or agent runs one of its tools, the plugin sends two things over HTTPS to the Orbitech API at `https://api.orbitechllc.com`:

1. **Your Orbitech API key** (`orb_live_...`), in the `Authorization` header. Dify stores the key in the plugin credentials. The plugin does not write it to disk or logs, and it does not include it in error messages.
2. **The inputs you or the AI application provide to the tool.** Depending on the tool, these can include:
   - names of individuals, companies, vessels or aircraft, and optional country, date-related or identifier fields (NPI, UEI, CAGE), for sanctions and exclusion screening;
   - cryptocurrency wallet addresses;
   - e-invoice XML, which can contain names, addresses, tax IDs and amounts;
   - bank and payment files (NACHA ACH, BAI2, SWIFT MT940, ISO 20022), which can contain account numbers, names and transaction amounts;
   - ANSI X12 EDI files, which for healthcare transactions (such as 835 or 837) can contain patient and claim information;
   - business identifiers (entity name, EU VAT number, LEI, SIREN/SIRET, UK company number);
   - a stock ticker or SEC CIK;
   - SBOM JSON content;
   - a domain name.

The plugin contacts no other host. It has no analytics or tracking.

Do not send real patient data or protected health information (PHI) through any tool, including X12Forge; use synthetic or de-identified data for healthcare EDI.

## How the Orbitech API handles that data

The following is based on the Orbitech API privacy policy (https://api.orbitechllc.com/privacy) and a review of the API gateway source code:

- Request contents are processed in memory to produce the response. The published policy states they are not stored after the response is returned.
- For billing and abuse prevention, the API stores account records tied to the API key: Stripe customer and checkout identifiers, prepaid credit balances, and a usage record for each call (API key ID, product, endpoint, credits charged, status code, latency and time). The usage record can also hold a short summary, such as the detected file format or whether a document was valid, or an error message when a request fails to process.
- **Exception to zero retention:** for business verification (EntityProof), the API caches public registry lookup results (for example from GLEIF or EU VIES) in Cloudflare's cache, keyed by the identifier or name that was looked up, for up to about one hour.
- Orbitech states that it does not sell personal data.
- Payments are processed by Stripe under Stripe's privacy policy (https://stripe.com/privacy). The plugin itself does not handle payments.

## Third-party sources queried by the Orbitech API

For some checks, the Orbitech API queries public sources using only the identifier, domain or package data submitted:

- SEC EDGAR (https://www.sec.gov/privacy), for company financials.
- GLEIF (https://www.gleif.org/en/meta/privacy-policy), EU VIES, the French company search (recherche-entreprises.api.gouv.fr), UK Companies House and SAM.gov, for business verification.
- OSV.dev (https://osv.dev), for known-vulnerability lookups on SBOM package names and versions.
- Public DNS resolvers, and the domain being assessed, for domain security checks.

Sanctions screening compares the submitted name or identifier against official lists that Orbitech has already downloaded; the submitted name is not sent to the list publishers.

## Retention and deletion

To ask about, correct or delete account data associated with your API key, contact Orbitech LLC at alphaglobalmedia@gmail.com. How long usage records are kept is not stated in the published policy.

## Contact

Orbitech LLC, alphaglobalmedia@gmail.com. API documentation, privacy policy and terms: https://api.orbitechllc.com, https://api.orbitechllc.com/privacy, https://api.orbitechllc.com/terms.
