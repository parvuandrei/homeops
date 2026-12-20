# Changelog

## 1.0.0 - 2026-12-21

First shareable HomeOps release.

### Added

- Modular infrastructure monitoring workflows.
- Persistent incident state and notification outbox.
- Independent notification processing.
- Telegram and Gmail notifications.
- Detailed application, network and internet telemetry.
- Execution history and operational KPIs.
- Interactive infrastructure dashboard.
- On-demand production health checks.
- Standalone Python dashboard and systemd service.
- Authenticated HTTPS access through Caddy.
- AI-assisted incident diagnostics.
- AI Infrastructure Copilot with three read-only tools.
- Scheduled daily AI operational briefing.
- Sanitized workflow exports and deployment examples.
- Product documentation, architecture and acceptance tests.

### Validated

- Incident detection and recovery.
- Duplicate notification suppression.
- Multi-channel notification processing.
- Graceful handling of unavailable network telemetry.
- Production execution journaling.
- Agent tool selection and read-only behavior.
- Integrated dashboard and Copilot interaction.
- Daily briefing generation and delivery.

### Known limitations

- No global concurrency guarantee or exactly-once delivery.
- No automatic remediation.
- No independently verified SLA or uptime guarantee.
- Limited onboarding automation and deployment portability.
- Backup and restoration require further validation.
