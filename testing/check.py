"""Offline checks for the reviewed Power Platform configuration."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDENT = ROOT / "student-support-agent"
MONITOR = ROOT / "autonomous-incident-monitor"


def read(folder, name):
    return json.loads((folder / name).read_text(encoding="utf-8"))


class ExportTests(unittest.TestCase):
    def test_student_choice_codes(self):
        columns = read(STUDENT, "schema.json")["columns"]
        actions = read(STUDENT, "create.json")["actions"]
        params = actions["Add_a_new_row"]["inputs"]["parameters"]
        for field in ("cr09c_category", "cr09c_urgency"):
            embedded = re.search(r"json\('([^']+)'\)", params["item/" + field])
            self.assertIsNotNone(embedded)
            self.assertEqual(json.loads(embedded[1]), columns[field]["choices"])

    def test_topic_bindings(self):
        topic = (STUDENT / "topic.yaml").read_text()
        self.assertIn("text_5: =System.User.Id", topic)
        self.assertRegex(topic, r"text: =Topic.LookupTicketID\s+text_1: =System.User.Id")
        self.assertIn("condition: =Topic.TicketFound = true", topic)

    def test_lookup(self):
        actions = read(STUDENT, "lookup.json")["actions"]
        params = actions["List_rows"]["inputs"]["parameters"]
        self.assertEqual(params["$top"], 1)
        self.assertEqual(params["$select"], "cr09c_ticketid,cr09c_ticketstatus")
        for part in ("and cr09c_studentuserid eq", "toUpper(trim(", "cr09c_ticketid eq null and cr09c_ticketid ne null"):
            self.assertIn(part, params["$filter"])
        body = actions["Respond_to_the_agent"]["inputs"]["body"]
        self.assertEqual(set(body), {"ticketfound", "ticketstatus"})
        self.assertIn("FormattedValue", body["ticketstatus"])

    def test_event(self):
        flow = read(MONITOR, "on-create.json")
        trigger, = flow["triggers"].values()
        params = trigger["inputs"]["parameters"]
        self.assertEqual(params["subscriptionRequest/message"], 1)
        self.assertEqual(params["subscriptionRequest/entityname"], read(MONITOR, "schema.json")["table"])
        action, = flow["actions"].values()
        self.assertEqual(action["inputs"]["host"]["operationId"], "ExecuteCopilot")

    def test_write_fields(self):
        tool = (MONITOR / "update-inputs.yaml").read_text()
        fields = re.findall(r"propertyName: item\.'(\w+)'", tool)
        self.assertCountEqual(fields, ["cr09c_" + name for name in
            ("category", "severity", "recommendedresolution1", "escalationrequired", "incidentstatus")])
        self.assertLessEqual(set(fields), set(read(MONITOR, "schema.json")["columns"]))

    def test_links(self):
        for page in ROOT.rglob("*.md"):
            for path in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if not path.startswith(("https://", "#")):
                    self.assertTrue((page.parent / path).exists(), path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
