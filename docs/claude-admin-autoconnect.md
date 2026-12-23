# Claude Team & Enterprise Auto-Connect Guide for Lab Admins

Claude Team and Enterprise organizations can connect researchers directly to
Tara (`https://tara.tahoebio.io/mcp`) using Claude-issued auto-connect. No
static API keys or shared credentials are created; each researcher receives an
individual, standard unprivileged Tara account with per-account quotas and
audit isolation.

Individual researchers outside a managed organization can continue to sign in
interactively with their email address or Google via the standard browser
flow in [docs/install.md](install.md).

## Set up your lab in 4 steps

1. **Add the Tara connector in Claude.** Open
   [Claude connector settings](https://claude.ai/admin-settings/connectors) for
   your Team or Enterprise organization and add the remote MCP server URL:

   ```text
   https://tara.tahoebio.io/mcp
   ```

   Do not add custom headers, tokens or credentials.

2. **Copy your organization issuer URL.** Under the connector's authentication
   options, choose Claude's published identity and open the Claude-issued
   auto-connect setup. Copy your organization's exact issuer URL. Leave the
   tenant ID blank.

3. **Request allowlisting.** Email [tara@tahoebio.ai](mailto:tara@tahoebio.ai)
   with:
   - Your organization name and primary administrator contact.
   - Your exact Claude organization issuer URL.
   - Your preferred onboarding rule:
     - **Domain allowlisting (recommended for labs):** list your verified
       institutional email domain(s) (for example, `lab.edu`). Approved
       researchers are auto-provisioned on their first verified connection with
       standard Tara access — no manual account pre-registration required.
     - **Explicit member roster:** list the exact verified email addresses you
       want authorized.

4. **Test and roll out.** Once Tahoe confirms your organization is allowlisted,
   run **Test connection** in Claude connector settings with a consenting
   member. Start a Claude session and ask:

   > List my available Tahoe dataset releases and the measurements available in each.

   Confirm `list_releases()` returns the expected releases for your account
   before rolling the connector out to the rest of your lab.

## Security and access guarantees

- **No static secrets:** Authentication uses signed short-lived assertions
  verified against your organization's pinned public keys, with audience and
  replay checks.
- **Exact domain matching:** Domain allowlisting matches exact lowercase
  domains only. Wildcards are rejected, and subdomains are not matched unless
  explicitly listed and approved.
- **Verified identity required:** Requests without a verified email claim are
  denied when domain or email allowlisting is configured.
- **Least privilege:** Auto-provisioned accounts receive standard unprivileged
  Tara access with no elevated roles or administrative group claims.
- **Immediate revocation:** Existing account revocations block tool calls
  immediately. To add or remove domains, update a member roster, or disable
  your organization's issuer, email [tara@tahoebio.ai](mailto:tara@tahoebio.ai).

## Optional: managed Claude Code plugin updates

For researchers using Claude Code alongside Claude Team/Enterprise, an
organization administrator can also centrally configure the Git marketplace and
auto-updates via managed `extraKnownMarketplaces["tahoe-public"]` (`autoUpdate: true`)
and `enabledPlugins["tara@tahoe-public"]: true`. See [docs/install.md](install.md)
for details.

## Launch announcement CTA snippet

Ready-to-paste paragraph for announcement posts, lab newsletters or Slack:

> **Connect your entire lab to Tara in minutes.** Research teams on Claude Team
> or Enterprise can now request one-click auto-connect for Tara
> (`https://tara.tahoebio.io/mcp`) with institutional domain allowlisting — no
> manual API keys, and every researcher gets an isolated, standard Tara account
> to query Tahoe-100M and the validated pathways from the
> [Tahoe Signatures preprint](https://www.biorxiv.org/content/10.64898/2026.12.03.771174v1).
> Lab admins can copy their Claude organization issuer URL from connector
> settings and email **tara@tahoebio.ai** to enable access for their group.
