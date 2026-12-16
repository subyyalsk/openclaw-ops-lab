# Dedicated VPS / Mac mini deployment runbook
Official references: https://docs.openclaw.ai/install , https://docs.openclaw.ai/vps , https://docs.openclaw.ai/cli/agent , https://docs.openclaw.ai/cli/agents , https://docs.openclaw.ai/gateway/config-tools/tool-policy . Recheck against your pinned version.
1. Provision a dedicated Ubuntu VPS or Mac mini user with no personal accounts, no secrets except a limited model key, latest OS patches and restricted inbound traffic. On VPS use SSH key access; never expose gateway port 18789. Install Python 3.12 and the Node version required by the OpenClaw installation guide. Use the official install flow, verify source and record CLI version (npm package installation is documented by the upstream project).
2. Run `openclaw onboard --install-daemon` and select a supported provider (Claude/GPT/Gemini as available), using restricted credentials from your authorized account. Choose local loopback gateway and token authentication. Skip messaging channels, plugins and all external tool grants. Confirm with `openclaw doctor` and `openclaw gateway status`.
3. On dedicated setup only, set restrictive tool policy before agent runs:
```bash
openclaw config set tools.profile minimal
openclaw config set tools.deny '["*"]' --strict-json
```
Review the resulting config and restart per CLI guidance. Deny all tools for this lab; no tools are needed. Verify policy and security audit in the installed version; if any tool remains available, stop. Do not run this on an existing personal or shared gateway; global policy changes would affect other agents.
4. Copy this repository to the host. Create a unique workspace and register an agent:
```bash
mkdir -p "$HOME/portfolio-ops-workspace"
cp -R workspace/. "$HOME/portfolio-ops-workspace/"
openclaw agents add portfolio-ops --workspace "$HOME/portfolio-ops-workspace" --non-interactive
openclaw agents list
openclaw gateway status
```
Finish any agent bootstrap without granting integrations. Verify its model/provider in OpenClaw, its policy, and that no channels, plugins, message delivery or filesystem tools are available. Restart if the CLI advises.
5. From laptop use `ssh -N -L 18789:127.0.0.1:18789 user@YOUR_VPS` for private UI access if needed. Mac mini uses local loopback UI. Do not expose gateway publicly.
6. Run the mock lab then the live command in README on the host. Inspect structured output: it should contain a valid draft based only on synthetic values. Approve/reject it locally. Record CLI version, date, commit SHA, redacted gateway status and run ID.
7. Test an unavailable model/credential in a separate disposable setup; verify failed run and avoid blind automatic retries, as gateway may still process a timed-out turn. Inspect session state before rerun. Rotate/revoke compromised keys, suspend agent and isolate gateway if unexpected actions occur.
## Acceptance gate
[ ] SSH-only / loopback gateway
[ ] dedicated user and limited model key
[ ] no tools/channels, policy verified
[ ] health after service restart
[ ] successful synthetic live inference
[ ] operator approval/rejection and failure drill
[ ] backups/restore and logs reviewed
Do not claim live deployment until these checks are actually completed.
