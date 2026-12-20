# HomeOps

AI-assisted infrastructure monitoring and incident management,
powered by n8n.

## Overview

HomeOps proactively monitors applications, network infrastructure
and internet connectivity. It detects incidents, provides
AI-assisted investigation recommendations and delivers recovery
notifications.

Its goal is to reduce operational effort, improve incident
awareness and avoid repetitive alerts.

## Current capabilities

- Self-hosted infrastructure monitoring
- Unified application, network and internet health
- Incident detection and recovery tracking
- Duplicate notification suppression
- Telegram and Gmail notifications
- AI-assisted incident diagnostics
- Persistent notification processing
- Operational analytics
- Browser-accessible insights dashboard

## Architecture

Infrastructure
    -> Monitoring Orchestrator
    -> Incident Management
    -> Persistent Notification Queue
    -> Notification Worker
    -> AI Diagnostics / Telegram / Gmail

Operational telemetry
    -> Execution History
    -> Operational Analytics
    -> HomeOps Insights Dashboard

## Repository structure

- workflows/: Sanitized n8n workflow templates
- dashboard/: Dashboard source code
- deployment/: Example deployment configuration
- docs/: Documentation and product roadmap
- screenshots/: Product demonstration

## Security

Workflow exports contain placeholder configuration.
Credentials must be created or reconnected in n8n.

Never commit real credentials, encryption keys,
private configuration or runtime data.

## Project status

Working home-lab prototype. The first shareable release,
v1.0, is under development.

Automated retries, advanced recovery and production-grade
security hardening remain future work.

See docs/roadmap.md for upcoming capabilities.
