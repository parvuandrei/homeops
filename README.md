# HomeOps

**Know what went wrong, understand what to investigate,
and know when it is back.**

HomeOps is a self-hosted, AI-assisted infrastructure operations
platform built on n8n. It helps operators monitor infrastructure,
detect incidents, understand operational performance and access
evidence-based AI assistance from a single web interface.

## The problem

Infrastructure owners often rely on fragmented monitoring tools,
manual checks and repeated notifications. When something fails,
they must collect context themselves before investigating.

HomeOps brings monitoring, incident management, operational
insights and AI assistance together.

## Product capabilities

| Capability | User value |
|---|---|
| Infrastructure monitoring | Continuous visibility into applications, network devices and internet connectivity |
| Incident detection | Earlier awareness of infrastructure failures |
| Recovery notifications | Know when affected services recover |
| Duplicate alert suppression | Reduce unnecessary notification noise |
| Persistent notification queue | Track notification processing and delivery outcomes |
| Operational analytics | Understand reliability, incident activity and monitoring performance |
| Interactive dashboard | Explore component-level infrastructure health |
| AI incident diagnostics | Receive evidence-based investigation recommendations |
| AI Infrastructure Copilot | Ask questions and retrieve relevant operational evidence |
| Daily AI briefing | Receive a proactive infrastructure summary |
| Self-hosted deployment | Maintain control over deployment and credentials |

## V1.0

The first shareable release contains:

- 14 modular n8n workflows.
- Application monitoring for Jellyfin, Mealie and Home Assistant.
- UniFi network telemetry and firmware visibility.
- Internet reachability monitoring.
- Scheduled and on-demand production monitoring.
- Telegram and Gmail incident notifications.
- Persistent incident state and execution history.
- Standalone interactive dashboard with authenticated HTTPS access.
- Read-only AI agent with three operational tools.
- Scheduled AI-generated operational briefing.

## Architecture

HomeOps separates deterministic automation from AI reasoning.

- n8n manages workflow orchestration and integrations.
- Native Data Tables provide persistent operational state.
- An independent notification worker processes queued alerts.
- OpenAI provides advisory incident analysis and agentic reasoning.
- Python serves the standalone dashboard.
- Caddy provides authenticated HTTPS access.

See [Architecture](docs/architecture.md).

## Repository

| Directory | Contents |
|---|---|
| workflows | Sanitized n8n workflow templates |
| dashboard | Standalone dashboard application |
| deployment | Example deployment configuration |
| scripts | Workflow sanitization utility |
| docs | Architecture, setup and product documentation |
| tests | Acceptance test evidence |

## Getting started

See [Deployment and setup](docs/setup.md).

Workflow templates require environment-specific configuration,
credential binding and data table initialization before activation.

No credentials, live operational databases or raw workflow
backups are included intentionally.

## Validation

HomeOps V1.0 was validated in a real home-lab environment running
self-hosted n8n 3.6.8.

The integrated acceptance sequence covered application failure,
incident detection, notification delivery, duplicate suppression,
recovery, operational analytics, AI tool selection, dashboard
access and daily briefing generation.

See [Acceptance tests](tests/acceptance-tests.md).

## Product direction

- [Roadmap](ROADMAP.md)
- [Prioritized backlog](BACKLOG.md)
- [Product discovery](docs/product-discovery.md)
- [Release notes](CHANGELOG.md)
- [Demonstration guide](docs/demo-script.md)

## Limitations

HomeOps is a validated home-lab prototype, not a commercial
production-grade monitoring service.

Healthy sample percentages are not measured uptime. Internet
probe duration is not network latency. Notification provider
acceptance does not guarantee receipt.

AI recommendations are advisory. Automatic remediation,
exactly-once delivery, global concurrency protection,
multi-tenancy and independently verified availability
guarantees are outside V1.0 scope.

## Author

Andrei Parvu

Built as a hands-on exploration of workflow automation,
self-hosted platforms, operational reliability and agentic AI.
