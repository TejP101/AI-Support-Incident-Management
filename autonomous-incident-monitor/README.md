# IT Incident Monitor

The [Dataverse subscription](on-create.json) listens for added rows across the practice organization. A new row sends its event body and processing instructions to the agent. The [trigger](trigger.yaml) links that workflow to the agent. Updates do not satisfy the added-row event, so writing the result does not restart the same subscription.

## Decision rules

| Example | Category | Severity | Escalation required | Incident status |
|---|---|---|---|---|
| All employees lose Wi-Fi | Network | High | Yes | Escalated |
| Application partially unavailable | Software | Medium | No | Reviewed |
| Mouse disconnects, trackpad works | Hardware | Low | No | Reviewed |
| Suspected account compromise | Cybersecurity | High | Yes | Escalated |

These are expected classifications. See [test evidence](../testing/README.md) for observed results.

The [instructions](instructions.txt) limit processing to **New** incidents. The [tool](update-inputs.yaml) targets the IT Incidents table and supplies a record ID plus five values. For each decision above it also writes a short, plain-text recommendation. The title and description remain input fields.

## What the initial row tells us

The [exported choices](schema.json) default to Network, Medium, False and New. A new row showing those values alone cannot establish that the agent ran. Check the row ID, resolution and final status against the activity log.

A longer recommendation produced a truncation error during testing. The schema reports a 4,000-character maximum. Asking for fewer than 100 characters produced a successful write. The underlying mismatch remains unresolved.

## Before wider deployment

The New check is in the prompt. The event subscription has no status filter, and the model fills the record ID and escalation fields. Bind the target directly to the trusted event ID, verify current status again before writing and derive the flag and status from validated severity. Pass only required fields to the model. Restrict connector permissions and add a human notification step if an on-call response is required.
