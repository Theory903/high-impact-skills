# End-to-end acceptance for a web feature

## WEB-A · Map the action
For each critical journey use a short record with actor, route, starting state, intent, request, server decision, persisted effect, displayed result and recovery. Mark unknown values. If the API is unavailable, isolate the missing boundary and verify the rest with clearly labeled fixtures. Avoid presenting fixtures as a live connection.

## WEB-B · Worked example
A manager assigns a lead. Limit the owner selector to eligible people. Send only the permitted change, include the record version where supported and distinguish clearing an assignment from leaving it unchanged. During submission prevent duplicate actions for this record. On success reconcile detail and list from the authoritative response, then reload. On permission failure discard prohibited data and show an actionable explanation. On a stale version retrieve the current state, retain safe edits for review and prevent blind overwrite.

| Test | Expected observation |
|---|---|
| Refresh and browser Back | Assignment persists and original search context returns |
| Competing update | User sees conflict and can resolve without losing unrelated work |
| Session or organization changes mid-request | No prior tenant data appears |
| Narrow viewport and keyboard | Selector, submit and recovery remain reachable |
| Empty owner list | Explain eligibility or permissions with a useful next action |

## WEB-C · Locate the defect
If no request leaves, inspect events and validation. If the request is wrong, inspect form normalization and transport. If the response is correct but the screen disagrees, inspect cache identity and render state. If reload loses the result, inspect persistence and read consistency. Report the actual path verified, any mocked boundary and remaining gap.
