# Directory Listing Copy & Metadata Drafts

Public-safe copy and metadata drafts for publishing or refreshing Tara across
MCP directories. Every entry points strictly at the approved public endpoint
(`https://tara.tahoebio.io/mcp`) with zero embedded credentials.

> Check dataset and panel availability with `list_releases()` before promising
> account-specific capabilities. The Tahoe Signatures panel
> (`tahoe-signatures/v03`) is described in the
> [bioRxiv preprint](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1).

## Official MCP Registry (`server.json`)

```json
{
  "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
  "name": "io.tahoebio/tara",
  "title": "Tara by Tahoe Labs",
  "description": "Read-only access to Tahoe Bio's single-cell perturbation data, drug annotations, differential expression, and validated pathway readouts.",
  "repository": {
    "url": "https://github.com/tahoebio/tahoe-public-plugins",
    "source": "github"
  },
  "version": "0.5.7",
  "remotes": [
    {
      "type": "streamable-http",
      "url": "https://tara.tahoebio.io/mcp"
    }
  ]
}
```

Confirm the current registry schema version and namespace verification
requirements for `io.tahoebio` before submitting.

## Cursor Directory

- **Name:** Tara by Tahoe Labs
- **Category:** Scientific Research / Bioinformatics
- **Server URL:** `https://tara.tahoebio.io/mcp` (Streamable HTTP, OAuth sign-in with email address or Google)
- **Tagline:** Query 100M+ single-cell drug perturbation profiles and validated pathway readouts directly from your agent.
- **Description:**
  Tara connects your AI agent to Tahoe Bio's public single-cell perturbation
  data service (`https://tara.tahoebio.io/mcp`). Look up drugs, doses, cell
  lines, genes and drug annotations; retrieve expression, drug-versus-vehicle
  differential expression, perturbation markers, pathway scores, phenotypes and
  embedding distances from matched vehicle. Where advertised by the server, use
  validated signature readouts from the Tahoe Signatures panel
  ([bioRxiv preprint](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1))
  with evidence and caveats. Research use only — not clinical or patient
  treatment advice.
- **Starter prompts:**
  - `Which MEK and RAF inhibitors are in Tahoe's data?`
  - `Which validated readout measures HDAC response in Tahoe's data, and how does Panobinostat score?`
  - `Does binimetinib up- or down-regulate KRAS signaling in Tahoe's data?`
- **Links:**
  - Website: `https://tara.tahoebio.io/`
  - Docs: `https://tahoebio.github.io/tahoe-public-plugins/tara/`
  - Repo: `https://github.com/tahoebio/tahoe-public-plugins`
  - Support: `https://github.com/tahoebio/tahoe-public-plugins/issues`

## Smithery

- **Display Name:** Tara by Tahoe Labs
- **Transport:** Remote Streamable HTTP (`https://tara.tahoebio.io/mcp`)
- **Authentication:** OAuth (email address or Google; no API key required)
- **Summary:** Explore single-cell drug-response data, differential expression, and validated cancer-process readouts from Tahoe Bio.
- **Description:**
  Query Tahoe Bio's public Frontier Scale single-cell perturbation atlases
  without downloading gigabytes of matrices. Tara exposes 18 structured tools
  covering drug/dose discovery, gene and cell-line resolution, pseudobulk
  expression, drug-versus-vehicle differential expression, pathway scores,
  phenotypes, embedding distances, perturbation markers, and guarded read-only
  SQL. When advertised for your account, the Tahoe Signatures panel
  (`tahoe-signatures/v03`,
  [bioRxiv preprint](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1))
  provides validated readouts for 34 of 42 cancer processes (39 released
  signatures) and reports explicitly when no validated readout exists.
  Emerald Bay availability depends on server release and account rollout; check
  `list_releases()` to confirm active datasets. Research use only.
- **Tags:** `single-cell`, `perturbation`, `drug-discovery`, `gene-expression`, `pathways`, `bioinformatics`, `mcp`
- **Privacy & Terms:** `https://tara.tahoebio.io/privacy` · `https://tara.tahoebio.io/terms`

## Glama

- **Display Name:** Tara by Tahoe Labs
- **Endpoint:** `https://tara.tahoebio.io/mcp` (Streamable HTTP, remote hosted)
- **License:** Apache-2.0 (plugin code & manifests); CC BY 4.0 (skills & docs); Tahoe-100M data is CC0; Emerald Bay source data is CC BY 4.0.
- **Overview:**
  Tara is Tahoe Bio's public remote MCP server and plugin for drug-discovery
  analyses over single-cell perturbational transcriptomics. Sign in with your
  email address or Google — no local database, credentials or warehouse setup
  required. Claude Team and Enterprise lab admins can request domain-allowlisted
  auto-connect via [tara@tahoebio.ai](mailto:tara@tahoebio.ai)
  ([setup guide](claude-admin-autoconnect.md)).
- **Highlights:**
  - 18 scientific discovery and operational tools (read-only data queries, query cancellation and optional user-requested feedback, plus guarded SQL with 1,000-row / 40 KB bounds).
  - Preprint-backed pathway validation via `tahoe-signatures/v03` ([bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1)): `get_validated_signatures` names the validated readout (for example, `HELLER_HDAC_TARGETS_UP` for HDAC response and `PROGENY_MAPK_A` for KRAS/MAPK) and refuses to substitute sets when validation failed.
  - Dataset-explicit discovery via `list_releases()`: Tahoe-100M is generally available; Emerald Bay availability depends on server release and rollout.
  - Research use only; not clinical or patient treatment advice.
- **Links:**
  - Docs: `https://tahoebio.github.io/tahoe-public-plugins/tara/`
  - Install: `https://tara.tahoebio.io/install.md`
  - Issues / Support: `https://github.com/tahoebio/tahoe-public-plugins/issues`
  - Privacy: `https://tara.tahoebio.io/privacy`
  - Terms: `https://tara.tahoebio.io/terms`
