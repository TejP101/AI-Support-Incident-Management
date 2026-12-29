# Student Support Ticket Agent

The support topic separates the student's contact address from the identity used for lookup. A user may enter an email address during intake. Both flow calls take the user ID from `System.User.Id`.

## Create a ticket

1. The [topic](topic.yaml) collects an email and issue description. Only the description goes into the [classification prompt](ticket-classifier.json).
2. AI Builder returns a short title, one of five categories and an urgency level. For a damaged campus ID with a working digital alternative, the expected labels are **Campus Services** and **Low**.
3. The [creation flow](create.json) translates those labels to local Dataverse choices and stores the original description. Dataverse assigns a ticket number using `TKT-{SEQNUM:4}`. The topic displays a confirmation only when it receives a nonblank number.

| Creation input | Source | Dataverse column |
|---|---|---|
| text | Generated title | cr09c_newcolumn |
| text_1 | Contact email | cr09c_studentemail |
| text_2 | Original issue | cr09c_issuedescription |
| text_3 | Category | cr09c_category |
| text_4 | Urgency | cr09c_urgency |
| text_5 | Signed-in ID | cr09c_studentuserid |

The [schema](schema.json) defines **Open**, **In Progress** and **Closed**. Staff status changes are outside this agent's scope. Category and urgency keys are exact after trimming, so an unexpected label can fail the mapping.

## Check status

The [lookup flow](lookup.json) uses a separate pair of inputs. It trims and uppercases the ticket number and trims the user ID. The OData expression escapes apostrophes, joins both comparisons with AND and uses an impossible predicate for blank input. It requests only the ticket number and status, with a one-row limit.

| Result | Topic behavior |
|---|---|
| Matching row | Show the submitted number and formatted status label |
| Match without formatted label | Display “Status unavailable” |
| Missing ticket, blank owner or different owner | Return the same generic message |

The form of the number shown in chat preserves the student's input. Only the database query normalizes case.

## Boundaries

The [original agent instructions](instructions.txt) request email notifications. Neither exported student flow sends email. The demonstrated confirmation is in chat. The filter relies on the trusted topic binding. Before wider use, restrict direct flow access, enforce Dataverse permissions, reject missing identities before creation and test with two independent accounts.
