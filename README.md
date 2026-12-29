# AI Support & Incident Management

Two Microsoft Copilot Studio agents use Dataverse in different ways. A student starts a conversation to file or track a support ticket. A new IT incident starts a separate workflow that assesses impact and records a recommended response.

**Microsoft Copilot Studio · Power Automate · Dataverse · AI Builder · Power Fx**

| Project | Entry point | What to inspect |
|---|---|---|
| [Student Support Ticket Agent](student-support-agent/) | Student request | [Topic bindings](student-support-agent/topic.yaml) and a [two-field lookup](student-support-agent/lookup.json) that checks the signed-in user |
| [IT Incident Monitor](autonomous-incident-monitor/) | New Dataverse row | [Event flow](autonomous-incident-monitor/on-create.json) and [update tool](autonomous-incident-monitor/update-inputs.yaml) that writes five fields |

## Follow a request

```mermaid
flowchart TD
    A[Student] --> B{Support topic}
    B -->|Create| C[AI Builder classification]
    C --> D[Create ticket flow]
    D --> E[(Student tickets)]
    D -->|Ticket number| A
    B -->|Check| F[Lookup by ticket and user ID]
    F -->|Query| E
    F --> G[Status or generic miss]
    H[(IT incidents)] -->|Row added| I[Power Automate]
    I --> J[Incident monitor]
    J --> K{Severity}
    K -->|High| L[Escalated · flag on]
    K -->|Medium or Low| M[Reviewed · flag off]
    L --> N[Update incident]
    M --> N
    N -->|Update only| H
```

A test ticket returned **Open** for its owner, including a lowercase ticket number. A lookup with a mismatched ID returned **Not Found**. In the incident test, a company-wide Wi-Fi outage changed from the default Medium severity to **High** and the row was marked **Escalated**. The flag records a decision. The workflow does not page an engineer or execute a repair.

## Review this repository

- [Test evidence and replay steps](testing/README.md) separate observed behavior from follow-up tests.
- Run `python3 testing/check.py` with Python 3.9+ for offline checks on the exported configuration. No tenant or credentials are required.
- [Source and rebuild notes](SOURCE.md) explain what was extracted, how to reconnect components in a sandbox and what remains unverified.

This is a portfolio snapshot of a practice project, based on unmanaged solution **1.0.0.1**. It contains selected implementation files and documentation. Keep the original importable ZIP private.
