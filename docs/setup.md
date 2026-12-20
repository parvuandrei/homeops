# HomeOps Installation Guide

## Requirements

- Linux server with persistent storage.
- Docker and a self-hosted n8n instance.
- n8n 3.6.8, the version used for V1.0 validation.
- Python 3 for the standalone dashboard.
- Caddy for authenticated HTTPS access.
- UniFi Network API access.
- OpenAI API access.
- Telegram bot and Gmail credentials.

The repository contains sanitized workflow templates, not a
complete backup of the author's running infrastructure.

## 1. Deploy n8n

Install and configure self-hosted n8n with a persistent data volume.

Configure the desired timezone, encryption key management,
execution retention and restart policy.

Restrict the n8n administration interface to trusted access,
such as SSH port forwarding.

Do not expose n8n or the internal dashboard APIs directly
to the public internet.

## 2. Create Data Tables

Create the following three tables in n8n.

### homeops_state

| Column | Type |
|---|---|
| key | String |
| snapshot | String |

Initialize one infrastructure state record using the key
`infrastructure`. The initial snapshot must be valid JSON
compatible with the orchestrator's incident transition logic.

Verify the initial-state handling before enabling the schedule.

### homeops_executions

| Column | Type |
|---|---|
| executionId | String |
| executionMode | String |
| timestamp | String |
| durationMs | Number |
| overallStatus | String |
| applicationStatus | String |
| networkStatus | String |
| internetStatus | String |
| activeIncidents | Number |
| newIncidents | Number |
| recoveredIncidents | Number |
| changedIncidents | Number |
| ongoingIncidents | Number |
| notificationRequired | Boolean |
| deliveryStatus | String |
| aiStatus | String |
| aiTokens | Number |
| applicationDetails | String |
| networkDetails | String |
| internetDetails | String |

The three detail columns contain serialized JSON snapshots.

### homeops_outbox

| Column | Type |
|---|---|
| outboxKey | String |
| source | String |
| payload | String |
| status | String |
| telegramStatus | String |
| gmailStatus | String |
| attempts | Number |
| nextAttemptAt | String |
| lastAttemptAt | String |
| lastError | String |
| telegramMessageId | String |
| gmailMessageId | String |
| leaseUntil | String |

Leave the execution journal and outbox initially empty.

The n8n-generated row ID and creation/update timestamps do
not need to be created manually.

## 3. Import workflows

Import the 14 JSON templates from the workflows directory
into a new or dedicated n8n project.

The templates retain workflow IDs to preserve references
between related workflows.

Do not import over existing workflows with matching IDs
without first creating a backup and reviewing the impact.

After importing, verify:

- Sub-workflow references.
- AI workflow tool references.
- Data Table selections.
- Trigger configuration.
- All credential bindings.

The exported templates are intentionally inactive.

## 4. Configure credentials

Create and assign the following credentials in n8n.

| Credential | Type | Purpose |
|---|---|---|
| UniFi Network API | Header Auth | Local network telemetry |
| HomeOps Internal API | Header Auth | Protected dashboard and Copilot endpoints |
| Telegram account | Telegram API | Incident notifications |
| Gmail account | Gmail OAuth2 | Notifications and daily briefing |
| OpenAI account | OpenAI API | Incident diagnostics and AI Copilot |

Use the X-API-KEY header for the UniFi integration.

Use X-HomeOps-Key for the internal HomeOps API credential,
with a separately generated strong secret.

Never reuse the UniFi credential for the HomeOps Internal API.

Configure proper certificate trust for the UniFi integration.
Ignoring TLS errors was used as a temporary laboratory
workaround and is not recommended for a production deployment.

Do not commit credential values or encryption keys to Git.

## 5. Configure infrastructure monitoring

Open the Application Health workflow and configure:

- Application names.
- Health-check endpoints.
- Service categories.
- Service criticality.

Open the UniFi Telemetry workflow and configure:

- The actual local console address.
- The UniFi credential.
- Site discovery and device retrieval.

Configure notification recipients:

- Telegram chat ID.
- Gmail recipient address.

Replace all example addresses, redacted placeholders and
deployment-specific identifiers.

Review schedules for the Orchestrator, Notification Worker
and Daily AI Briefing.

## 6. Publish workflows

Publish dependent workflows before their callers.

Suggested order:

1. Application Health.
2. UniFi Telemetry.
3. Internet Health.
4. AI Incident Diagnostics.
5. Notification Dispatcher.
6. Queue Notification.
7. Tool - Current Health.
8. Tool - Incident History.
9. Operational Analytics.
10. AI Infrastructure Copilot.
11. Insights Dashboard.
12. Notification Worker.
13. Orchestrator.
14. Daily AI Briefing.

Validate the individual components before enabling unattended
scheduled monitoring and notification delivery.

## 7. Deploy the standalone dashboard

Copy dashboard/server.py to the intended runtime directory.

Create a file named api-key alongside server.py, containing
the same secret as the HomeOps Internal API credential.

Restrict its permissions to the dashboard service account.

Run the application with Python 3.

The default internal dashboard listener is 127.0.0.1:8088.
The n8n API base address defaults to 127.0.0.1:5678/webhook.

Review these addresses if your deployment topology differs.

## 8. Configure persistent operation and HTTPS

Use the example files in the deployment directory as a
starting point.

- Adjust the service account and filesystem paths.
- Set HOMEOPS_DASHBOARD_ORIGIN to the external HTTPS origin.
- Install the systemd service.
- Configure a Caddy site with authenticated HTTPS access.
- Replace example IP addresses and the LAN subnet.
- Generate and configure a password hash.
- Establish trusted certificate handling on client devices.

Restrict dashboard access to the intended local network or
authorized VPN clients.

The internal Python service and n8n administration interface
should remain protected.

Do not publish the example configuration without adapting it
to the environment.

## 9. Validate deployment

Follow the acceptance tests in tests/acceptance-tests.md.

Verify:

- All three monitoring domains.
- Incident detection and recovery.
- Duplicate notification suppression.
- Notification queue processing.
- Execution journal and detail snapshot persistence.
- Operational analytics.
- Dashboard HTTPS access.
- On-demand monitoring.
- Read-only Copilot tool execution.
- Daily AI briefing.

## Deployment limitations

The reference implementation was validated in the author's
home-lab environment. A completely new installation from the
sanitized repository has not yet been independently validated.

Environment-specific configuration, credential binding and
table initialization remain manual steps.

The Git repository is not a substitute for an encrypted
backup of the n8n runtime database, data tables and credentials.
