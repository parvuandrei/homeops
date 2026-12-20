# HomeOps Security Model

## Trust boundaries

- n8n administration is restricted to trusted access.
- The standalone dashboard is protected by authenticated HTTPS.
- Internal workflow APIs require a separate header credential.
- The dashboard API secret is retained on the server.
- AI tools expose selected operational evidence only.
- AI tools have no infrastructure modification permissions.

## Credential handling

Credentials are managed through native n8n credentials
or protected server-side configuration.

The dashboard runtime reads its internal API secret from
a restricted local file. The secret is not included in
browser JavaScript.

Use separate credentials for different integrations.

Preserve and protect the n8n encryption key when backing
up or migrating the instance.

Rotate credentials if they become exposed or invalid.

## Data handling

The OpenAI integration receives selected infrastructure
evidence for incident analysis and Copilot requests.

Operational journals and notification records can contain
sensitive infrastructure information. Apply appropriate
access controls, retention and backup policies.

No raw telemetry databases or execution histories are
intentionally included in this repository.

## Release sanitization

The export utility:

- Selects approved workflows.
- Removes credential bindings.
- Excludes execution pinning and static state.
- Replaces recognized private addresses and personal identifiers.
- Replaces recognizable hardcoded secret patterns.
- Preserves internal workflow dependencies.

Automated sanitization is not a guarantee of secret-free
source code. Review all exported content before sharing.

## Known security limitations

- UniFi TLS verification requires appropriate certificate trust.
- Operator authentication is not a complete role-based access model.
- Multi-tenant isolation has not been implemented.
- No independent penetration testing has been performed.
- Runtime database backup and restore require separate validation.
- AI output must be treated as untrusted advisory information.

HomeOps V1.0 is a home-lab reference implementation.
