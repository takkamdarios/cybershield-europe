# Security Policy

## Scope

CyberShield Europe is a **defensive** security operations, network monitoring and governance demonstration platform. It is designed for isolated personal labs and synthetic/public benchmark data only.

## Allowed use

- Authorized local lab traffic, generated test flows and labeled sample datasets
- Defensive analysis, detection evaluation on held-out public data, governance workflows
- Hardening, vulnerability triage and remediation of this project’s own code

## Prohibited use

- Scanning, probing or attacking external networks or third-party systems
- Capturing other users’ traffic or collecting real credentials
- Exposing vulnerable lab services to the public Internet
- Autonomous offensive actions via the AI assistant or MCP tools
- Claiming compliance certification from tool outputs

## Reporting vulnerabilities

Please open a private GitHub security advisory on [takkamdarios/cybershield-europe](https://github.com/takkamdarios/cybershield-europe) or contact the maintainer via GitHub. Do not open public issues for unfixed vulnerabilities that could enable abuse.

## Secrets

- Never commit `.env`, API keys, tokens, Terraform state or raw restricted datasets
- Use `.env.example` placeholders only
- Rotate any credential that may have been exposed

## AI and MCP

- Treat model outputs and untrusted log content as untrusted input
- MCP tools are read/summarize/draft only; no configuration changes or destructive actions
- Human review is required for incident reports and regulatory drafts
