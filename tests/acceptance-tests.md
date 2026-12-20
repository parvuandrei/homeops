# HomeOps V1.0 Acceptance Tests

Test date: 2026-12-21

Environment:
- Self-hosted n8n 3.6.8
- Docker deployment on Linux
- UniFi Network integration
- OpenAI integration
- Telegram and Gmail notifications
- Standalone dashboard behind Caddy HTTPS

## Acceptance results

| ID | Test | Result |
|---|---|---|
| REG-01 | Application health monitoring | PASS |
| REG-02 | UniFi telemetry collection | PASS |
| REG-03 | Internet reachability monitoring | PASS |
| REG-04 | Incident detection | PASS |
| REG-05 | Duplicate alert suppression | PASS |
| REG-06 | Recovery detection | PASS |
| REG-07 | Multi-channel notification delivery | PASS |
| REG-08 | Persistent notification queue | PASS |
| REG-09 | Historical telemetry and KPIs | PASS |
| REG-10 | Interactive dashboard | PASS |
| REG-11 | On-demand production execution | PASS |
| REG-12 | AI incident diagnostics | PASS |
| REG-13 | Integration failure handling | PASS |
| REG-14 | Agentic AI tool selection | PASS |
| REG-15 | Integrated AI Copilot | PASS |
| REG-16 | Daily AI briefing | PASS |
| REG-17 | Authentication and HTTPS | PASS |
| REG-18 | Automatic service startup | Configuration verified |

## Release evidence

- Final integrated regression completed successfully.
- Daily AI briefing validated.
- All 14 production workflows published.
- Dashboard systemd service active and enabled.
- Caddy service active.
- n8n port restricted to the server loopback interface.

## Test limitations

Validation was performed in the owner's home-lab environment.

No independent load, penetration, multi-tenant, disaster recovery
or extended availability testing has been performed.

Automatic service startup was verified through systemd
configuration, not a documented full reboot test.

