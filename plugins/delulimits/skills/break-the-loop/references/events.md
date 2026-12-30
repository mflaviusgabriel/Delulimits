# Optional local replay

From the break-the-loop skill directory pipe UTF-8 JSON to `python -B scripts/replay.py` (3.10+). Example synthetic input:

```json
{"required":["reload"],"artifact":"r1","events":[["attempt","parser-v2","lost-row"],["build","r2"],["check","reload","r2","pass",3,"report-2"]]}
```

Declare all mandatory checks up front. Optional mode is ship or push, limit and reviews default to 6 and 2. Use original allowances. Replay from the beginning with events in order.

* ["attempt", relevant state and input ID, failure signature or "ok"] records one material attempt. Use ok only for observed progress backed by the underlying comparison or diagnostic. Keep IDs stable for unchanged conditions. Sample repeats use ["sample", number]. A single ["pivot"] changes strategy without adding allowance.
* ["qa"] counts a pass. ["resume", spent attempts, spent passes] must match prior records. ["elapsed", whole percent] is cumulative. ["stop"] ends the record.
* ["build", ID] selects the current artifact and clears evidence even for reused names. Record every change to the candidate this way. Keep rejected experiments separate. ["check", requirement, ID, result, executed count, evidence locator] replaces that check. Results are pass, fail, skipped or blocked. Use one executed probe for an observed manual journey. ["target"] records a measured Push target after all checks pass.

Log attempts before their verification. Each attempt conservatively clears prior checks. A failed or missing check also revokes a recorded target. A resume marker cannot start a history.

Exit 0 means the supplied record supports ship, 2 means another decision or gaps, 1 means invalid input. Integrate ends search, close-review ends QA only. Continue still requires a useful next step. Do not equate any action with permission. The helper cannot authenticate observations, discover omitted events, judge feasibility, measure time or stop a worker.
