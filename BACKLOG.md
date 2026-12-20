# HomeOps Prioritized Backlog

Priorities are proposed for the next product increments.
They are based on observed risks and user needs.

| ID | Priority | User need | Acceptance criteria |
|---|---|---|---|
| H-01 | P1 | Avoid duplicate or inconsistent incident processing | Scheduled and on-demand executions use a shared concurrency guard |
| H-02 | P1 | Recover from temporary delivery failures | Bounded selective retries for definitively failed channels, without resending accepted messages |
| H-03 | P1 | Identify abandoned notification work | Expired claims detected and ambiguous outcomes flagged for review |
| H-04 | P1 | Know when HomeOps is unavailable | Independent watchdog detects missing monitoring cycles |
| H-05 | P1 | Detect broken integrations | Credential failures and stale or unavailable telemetry generate explicit integration-health signals |
| H-06 | P1 | Recover safely after system failure | Backup and restoration tested using clean infrastructure |
| H-07 | P1 | Control runtime data growth | Documented retention and cleanup policy |
| H-08 | P1 | Strengthen deployment security | Trusted UniFi TLS, least-privilege credentials and tested rotation |
| H-09 | P2 | Configure HomeOps without editing workflows | Centralized settings and editable monitoring inventory |
| H-10 | P2 | Investigate recurring problems | Component history, incident durations and configurable reporting windows |
| H-11 | P2 | Measure notification performance | End-to-end processing latency and unresolved delivery visibility |
| H-12 | P2 | Obtain richer connectivity insights | Verified latency, WAN failover and uptime telemetry where supported |
| H-13 | P2 | Retain useful AI findings | Persist Copilot history and monitor diagnostic usefulness and usage |
| H-14 | P2 | Reliably receive scheduled briefings | Integrate briefing delivery with the notification outbox |
| H-15 | P3 | Recover faster with assistance | Human-approved, reversible remediation with audit history |
| H-16 | P3 | Expand to additional environments | Validate multi-site use cases and customer onboarding |
| H-17 | P3 | Govern shared deployments | Role-based access, tenant isolation and administrative controls |

## Prioritization principles

1. Preserve existing working functionality.
2. Prioritize reliability and security before adding breadth.
3. Validate user value before increasing complexity.
4. Keep infrastructure changes under human control.
5. Measure outcomes rather than feature count.
