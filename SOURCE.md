# Export notes

Source solution — `AISupportandIncidentManagement`, version `1.0.0.1`, unmanaged. The supplied archive contained two bots, 31 agent components, three workflow definitions, two custom tables and one AI Builder model. The manifest listed no missing dependencies. Import into a clean tenant has not been tested.

| Files | Treatment |
|---|---|
| instructions.txt | Instruction text extracted from each agent's GPT metadata |
| topic.yaml | Custom support dialog with model and flow GUIDs replaced by symbolic references |
| ticket-classifier.json | AI Builder prompt array including the input slot |
| create.json, lookup.json, on-create.json | Original workflow triggers and actions with operation metadata and deployment wrappers omitted |
| trigger.yaml, update-inputs.yaml | Trigger link and tool input excerpts with deployment identifiers replaced |
| schema.json | Selected custom column metadata from customizations.xml, including actual choice values and defaults |

Standard dialog boilerplate, tenant URLs, connection references, publisher metadata, raw screenshots and the original ZIP are excluded. Logical column names are retained to trace inputs across files. The JSON and YAML are review copies. They are not a solution import package.

## Rebuild in a practice environment

1. Use a private copy of the original unmanaged solution if authorized. Otherwise recreate the two tables from the schema files and map your local names and choice codes. Both tables use a title column named `cr09c_newcolumn` in the export.
2. Configure Microsoft authentication and create local connections for Dataverse and Copilot Studio. Use synthetic data and limit access to the practice environment.
3. Recreate the classification prompt with one issue input and structured title, category and urgency outputs. Connect the two student flows and replace the symbolic references in the topic with the new model and flow identifiers.
4. Configure the incident agent with its instructions, added-row event and update tool. Map the new workflow ID and environment URL. Review the record targeting and permission caveats in the [monitor notes](autonomous-incident-monitor/README.md).
5. Run the [test plan](testing/README.md) before enabling unattended execution. Verify actual stored rows after each test.

Do not commit original exports, connection credentials, run histories or real student records.
