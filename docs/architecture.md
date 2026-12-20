# HomeOps Architecture

## Overview

HomeOps is a self-hosted, AI-assisted infrastructure operations
platform built around the n8n workflow engine.

It combines deterministic monitoring, persistent incident
management, asynchronous notifications, operational analytics
and read-only agentic AI.

## System architecture

```mermaid
flowchart TD
    User[Infrastructure Owner]
    Admin[Administrator]

    User -->|Authenticated HTTPS| Proxy[Caddy Reverse Proxy]
    Admin -->|SSH Tunnel| Editor[n8n Editor]

    Proxy --> Dashboard[HomeOps Dashboard]

    Schedule[Scheduled Monitoring] --> Orchestrator
    Dashboard -->|On-demand Check| Orchestrator

    subgraph Monitoring
        Orchestrator[HomeOps Orchestrator]
        Apps[Application Health]
        Network[UniFi Telemetry]
        Internet[Internet Health]

        Orchestrator --> Apps
        Orchestrator --> Network
        Orchestrator --> Internet
    end

    Orchestrator --> State[(Incident State)]
    Orchestrator --> Journal[(Execution Journal)]
    Orchestrator --> Outbox[(Notification Outbox)]

    subgraph Alerting
        Worker[Notification Worker]
        Diagnostics[AI Incident Diagnostics]
        Dispatcher[Notification Dispatcher]

        Outbox --> Worker
        Worker --> Diagnostics
        Worker --> Dispatcher
        Dispatcher --> Telegram[Telegram]
        Dispatcher --> Gmail[Gmail]
        Worker --> Outbox
    end

    Journal --> Analytics[Operational Analytics]
    Analytics --> Insights[Insights Dashboard Workflow]
    Outbox --> Insights
    Insights --> Dashboard

    Dashboard --> Copilot[AI Infrastructure Copilot]
    Copilot --> Current[Current Health Tool]
    Copilot --> History[Incident History Tool]
    Copilot --> Analytics

    Current --> Journal
    History --> Outbox

    Briefing[Daily AI Briefing] --> Copilot
    Briefing --> Gmail

    Diagnostics --> Model[OpenAI Model]
    Copilot --> Model
```

## Incident lifecycle

```mermaid
flowchart TD
    Start[Scheduled or On-demand Check] --> Collect[Collect Telemetry]
    Collect --> Aggregate[Generate Unified Health Report]
    Aggregate --> Compare[Compare Against Previous State]

    Compare --> Event{Incident Transition?}

    Event -->|No| Persist[Persist State and Metrics]
    Event -->|Yes| Queue[Queue Notification]
    Queue --> Persist

    Queue --> Worker[Notification Worker]
    Worker --> AI{AI Diagnostics Required?}

    AI -->|Yes| Analyze[Analyze Incident Evidence]
    AI -->|No| Dispatch[Dispatch Notifications]
    Analyze --> Dispatch

    Dispatch --> Results[Evaluate Channel Outcomes]
    Results --> Delivery[Persist Delivery Result]
```

## AI architecture

HomeOps uses two complementary AI patterns:

| Component | Pattern | Purpose |
|---|---|---|
| Incident diagnostics | Event-driven analysis | Interpret incident evidence and recommend investigation |
| Infrastructure Copilot | Tool-calling agent | Answer questions using operational data |
| Daily briefing | Scheduled agent invocation | Summarize infrastructure health proactively |

The Copilot has read-only access to three focused tools:

- Latest infrastructure health.
- Recorded incident history.
- Operational analytics.

The model does not have infrastructure management tools,
shell access, credential access or remediation permissions.

## Persistence

| Data table | Purpose |
|---|---|
| homeops_state | Previous infrastructure and incident state |
| homeops_executions | Execution journal, KPIs and component telemetry |
| homeops_outbox | Persistent notification queue and delivery outcomes |

## Deployment and trust boundaries

- n8n runs as a self-hosted Docker container.
- The n8n administration interface is accessed over SSH.
- The standalone dashboard runs as a systemd service.
- Caddy provides authenticated HTTPS access on the local network.
- Internal dashboard and automation endpoints use header authentication.
- Credentials are maintained outside the source repository.
- Selected operational evidence is sent to the configured AI provider.

## Design decisions

1. Deterministic logic owns incident detection and state transitions.
2. AI assists interpretation rather than controlling infrastructure.
3. Notification delivery is decoupled from monitoring.
4. Production monitoring statistics exclude editor test executions.
5. Missing telemetry is represented as uncertainty, not healthy status.
6. Historical health percentages are sample-based, not measured uptime.

## Known limitations

- Scheduled and on-demand checks do not yet share a global execution lock.
- The notification queue is not an exactly-once delivery system.
- Provider acceptance does not guarantee message receipt.
- AI responses require human review.
- Historical component telemetry starts from the introduction of
  detailed snapshot persistence.
- The daily briefing does not use the incident notification outbox.
- HomeOps does not yet have independent external self-monitoring.

