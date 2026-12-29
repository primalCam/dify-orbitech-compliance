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

The following follows the Orbitech API privacy policy (https://api.orbitechllc.com/privacy, effective December 28, 2026):

- The contents of requests (such as documents, names, identifiers, wallet addresses and domains) are processed in memory to produce the response. The API does not save request bodies as stored documents in its database. Limited records are kept:
  - **Usage records.** For calls made with an API key, the API stores one usage record per call: the API key's internal ID, product, endpoint, credits charged, status code, processing time and timestamp. A record can also hold a short outcome summary, such as the detected file format, whether a document was valid, or a match count. If a request fails to process, the record can hold the error message, and some error messages include a small fragment of the submitted document, such as an XML tag name.
  - **Business verification cache.** For EntityProof, the API caches public registry lookup results (for example from GLEIF, EU VIES or the French company register) in Cloudflare's cache and in short-lived server memory. The cache is keyed by the identifier or name that was looked up, and entries are kept for up to about one hour.
- Screening receipts are returned to you and are not stored by the API. A receipt contains a cryptographic hash of the screening query, not the query text.
- For billing and abuse prevention, the API stores account records tied to the API key: a SHA-256 hash of the key and a short key prefix, the email address provided at checkout (if any), Stripe customer, checkout and subscription identifiers, the credit balance and billing mode.
- Orbitech states that it does not sell personal data.
- Payments are processed by Stripe under Stripe's privacy policy (https://stripe.com/privacy). The plugin itself does not handle payments.

## Third parties that receive data from the Orbitech API

- Stripe, for payments and billing.
- Cloudflare, which hosts the API and stores its database and caches, and which may keep operational logs under its own terms.
- Public registries and data sources, which receive only the identifier, name, package or domain needed for the check: GLEIF (https://www.gleif.org/en/meta/privacy-policy), EU VIES and the French company search (recherche-entreprises.api.gouv.fr) for EntityProof; SEC EDGAR (https://www.sec.gov/privacy) for EdgarPulse; OSV.dev (https://osv.dev) for SbomShield package and version lookups; and Cloudflare's public DNS resolver for DomainPosture.
- The domain being checked. DomainPosture sends requests to the domain you submit, so the operator of that domain can see them.

Sanctions and exclusion screening compares the submitted name or identifier against official lists that Orbitech has already downloaded; the submitted name is not sent to the list publishers.

## Retention and deletion

Account and usage records are kept while the account is active and as needed for billing, security and legal purposes. To ask about, correct or delete account data associated with your API key, contact Orbitech LLC at alphaglobalmedia@gmail.com. Orbitech will delete it unless it needs to keep it for those purposes.

## Contact

Orbitech LLC, alphaglobalmedia@gmail.com. API documentation, privacy policy and terms: https://api.orbitechllc.com, https://api.orbitechllc.com/privacy, https://api.orbitechllc.com/terms.
