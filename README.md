# OpenClaw Ops Lab
An independent, draft-only agent deployment lab for Linux VPS / Mac mini. Includes a working local simulator, actual OpenClaw CLI adapter, isolated agent workspace and skill, structured run journal and human review.

## Local demo (Windows-friendly, Python 3.12, no dependencies)
```bash
python lab.py check
python lab.py run --task reporting --file examples/kpi.txt
python lab.py list
python lab.py review YOUR_RUN_ID approved
python -m unittest discover -s tests -v
```
The default mock mode makes zero AI calls. Replace YOUR_RUN_ID with the generated ID. Use rejected for a bad draft. Results are local SQLite draft records. No sending or publishing.
## Live mode
Follow docs/VPS.md first on a dedicated host; then run:
```bash
python lab.py run --task reporting --file examples/kpi.txt --mode live --agent portfolio-ops --confirm-isolated
```
The wrapper invokes the actual `openclaw agent` CLI with a fresh session key and JSON output, passing the task via stdin; it never passes --deliver. The operator must verify tool restrictions independently. The Python wrapper is not a sandbox and does not guarantee that an incorrectly configured agent won't act. Do not use a personal or existing connected gateway. Mock tests verify command construction, review and failures but do not verify actual OpenClaw execution. 
## Layout
workspace: dedicated OpenClaw agent instruction and skill; examples: fictional task; docs: infrastructure setup, acceptance and incident response; tests: offline unit/integration contract checks.
## Scope
Live execution requires OpenClaw, a supported provider, valid credentials, an isolated configuration and a host. No actual VPS or model account was accessed in this package. The journal may contain model output; protect its directory, use synthetic input, do not commit the database.
