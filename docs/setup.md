# HomeOps Setup

## Prerequisites

- Self-hosted n8n
- Applications with accessible health endpoints
- UniFi Network API access
- Telegram bot
- Gmail account and OAuth credentials
- OpenAI API credentials

## Data tables

Create the following data tables before configuring workflows:

- homeops_state: Current incident snapshot
- homeops_executions: Monitoring execution history
- homeops_outbox: Persistent notification requests

The installation currently requires manual table creation and
workflow configuration.

## Workflow installation

1. Import the workflow templates into a separate n8n instance.
2. Replace placeholder hostnames with actual infrastructure addresses.
3. Create and reconnect n8n credentials.
4. Configure data table schemas and reconnect table references.
5. Verify sub-workflow references.
6. Initialize the infrastructure state record.
7. Test application, network and internet collection.
8. Test notification delivery.
9. Publish the required sub-workflows.
10. Publish the notification worker and orchestrator.

## Recommended monitoring intervals

- Orchestrator: Every 3 minutes.
- Notification worker: Every 1 minute.

## Security considerations

- Use n8n encrypted credentials.
- Preserve and protect the instance encryption key.
- Configure trusted TLS certificates.
- Keep the dashboard authenticated.
- Never expose infrastructure data publicly.

The workflow templates require deployment-specific configuration.
They are not yet a one-click installation package.
