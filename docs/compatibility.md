# Compatibility

The install workflows cover Codex CLI, Claude Code and Google Antigravity. Installation and authenticated dataset access are recorded separately.

## Hosts and requirements

- Codex CLI or Claude Code, a Google account for the recorded sign-in route,
  and a browser for sign-in.
- Antigravity uses its own Google sign-in and a separate Tahoe authorization for the plugin.
- No Databricks account or credentials are required.
- See `docs/install-verification.md` for recorded Tahoe runs, their failures and
  limitations. No fresh Emerald host run has been recorded yet.
- The service also advertises sign-in with your email address or Google in its
  [install guide](https://tara.tahoebio.io/install.md). Email sign-in has no
  recorded end-to-end run in this repository; it is not claimed as tested here.
- Other hosts and offline data access are not claimed by this compatibility matrix.

## Google Antigravity

On November 24, 2026, Antigravity CLI 1.5.16 on macOS arm64 installed the
public Tara plugin from its GitHub folder URL. The original package loaded
only the skill. With native `mcp_config.json`, the installer registered one
skill and one MCP server. Both appeared on the enabled Tara plugin in
`agy plugin list --json`. Antigravity App 2.35.1 showed the skill and public endpoint under
**Customizations → Installed → tara**. After Tahoe OAuth, the MCP tab
reported 18 enabled tools. In a fresh desktop conversation, `list_releases`
returned `tahoe-100m/v1` and `emerald-bay/v1` for the tested account
(two releases, untruncated). The CLI independently returned the same two
identifiers in its structured tool output. A CLI `get_drug_info` lookup in
Tahoe-100M v1 returned MAP2K1 and MAP2K2 as binimetinib’s annotated targets.
The desktop `health` call reported server 0.5.7. The
[Antigravity setup guide](https://tahoebio.github.io/tahoe-public-plugins/tara/#antigravity)
includes the commands and the first-query check.

## Plugin and server versions

Both manifests retain the minimum server version 0.3.9 for existing Tahoe use.
The portable manifest uses `extensions["com.tahoebio"]["minServerVersion"]`;
the Claude adapter uses its supported `metadata["com.tahoebio"]["minServerVersion"]`. Compare versions numerically. A version check
alone never establishes a dataset's availability or numeric correctness.

| Plugin / route | Server requirement | Evidence / behavior |
|---|---|---|
| 0.3.4 Tahoe-100M | 0.3.9 or later | Legacy frozen record in `evals/tara/frozen-expected-0.3.x.md`. |
| 0.4.0 Tahoe-100M | 0.3.9 or later | Preserves legacy calls without a dataset argument; old numeric freezes apply only to their recorded versions. |
| 0.4.0 Emerald Bay | 0.4.0 or later plus advertised capabilities | Explicit dataset on every guide/data/SQL call; real host acceptance still required. |
| 0.5.0 Tahoe-100M and Emerald Bay | Unchanged from 0.4.0 | Legacy calls, including named `gene_sets` requests, are unchanged. |
| 0.5.0 validated signatures | 0.5.0 or later plus `validated_signatures` in discovery | The server default is off. Prepared and checked offline only; real host acceptance still required. |
| 0.5.5 validated signatures, panel release v03 | Unchanged; server 0.5.8 is the first to serve `tahoe-signatures/v03` | 42 processes evaluated (34 validated, 39 released signatures; [preprint](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1)). The skill reads the validated score source from the advertised panel release, so its rule holds for v02 and v03. Worked examples and eval cases are written for v03. Checked offline against the 0.5.8 tool schemas; real host acceptance still required. |

For an Emerald request, require a successful, untruncated `list_releases`
response with the Emerald entry and requested capabilities. A legacy Tahoe-only
response, an unknown version, absent capabilities or an access refusal must
produce an unavailable/unverified result, never a Tahoe fallback. `health`
may recover a missing version, but cannot replace capability discovery.

An account allowed to validate Emerald can see it while another account still
sees only Tahoe. The plugin does not enable access, choose validator accounts or
change server configuration. Installing or merging this plugin does not make
Emerald public.

## Scientific and host verification

The historical Tahoe freezes were taken during the server 0.3.9 to 0.3.10
upgrade window. Revalidate when server, release or guide version changes; do
not reuse those values as Emerald expectations. Emerald expected values must
come from independent pinned source evidence, never the candidate response.

Offline checks validate schemas, shipped examples, guide topics, package
contents and residue. Fresh installed-plugin sessions on both hosts must still
verify selection, capability refusals, numerical semantics, provenance,
truncation and pending handles against the actual remote MCP. Record exact
plugin/server/host versions and guide versions. Blocked or skipped required
cases are incomplete, not passes. See [the Emerald eval pack](../evals/tara/emerald-README.md) and
[install checks](install-verification.md).
