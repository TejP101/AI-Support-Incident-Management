# Verification

Run `python3 testing/check.py` from the repository root. It compares source definitions locally. It does not call a model, authenticate users or write records.

## Practice runs

These observations come from development screenshots and tester reports. The original screenshots include account and environment details and are excluded.

| Case | Observed outcome | Evidence |
|---|---|---|
| Damaged ID with digital fallback | Campus Services, Low, Open and a ticket number | Chat and table |
| Owner checks TKT-1004 | Found, Open | Flow response and chat |
| Lowercase tkt-1004 | Found, Open | Chat |
| Missing ticket | Generic failure | Chat |
| Mismatched user ID | False and Not Found | Manual flow response with an incorrect ID |
| Unassigned and simulated other-owner checks | Generic failure | Chat responses only, row setup unverified |
| Company-wide outage | Network, High, resolution populated, True, Escalated | Trigger replay and persisted row |
| Mouse with working alternative | Tester reported expected outcome | Autonomous execution log unverified |

## Repeat with synthetic data

1. Create a ticket as test account A. Confirm the stored owner matches A and the returned ticket number belongs to that row. Update the status to In Progress and check it using lowercase input.
2. As independent test account B, query A's number, then an unused number. Expect the same generic message in both cases. Ensure no title, status or owner appears. This two-account test is still pending.
3. In the practice incident table, create a Wi-Fi outage and a mouse issue. Record their row IDs. Verify both against the [decision table](../autonomous-incident-monitor/README.md). Check that each update leaves the other row unchanged.
4. Verify a partial application outage takes the Medium branch. Add an incident already marked Reviewed and check that no update occurs. Both are follow-up tests.
5. For unattended verification, use an authorized sandbox with the agent published. Create a fresh synthetic incident without replaying the trigger. Compare the activity timestamp and target ID with the updated row. Confirm a single update, no extra row and no second run from that update.
