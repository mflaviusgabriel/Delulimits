---
name: break-the-loop
description: Use when retries repeat a failure, fixes oscillate, optimization stalls or a review keeps reopening settled ground.
---

Reconstruct the last attempts from observations. Apply [shared limits](references/limits.md). Compare relevant state, input, failure and hypothesis, ignoring timestamps, worker identity and wording.

After two identical failures block that retry. Reproduce in a smaller case or instrument the boundary where good input becomes bad. For A/B/A preserve the safe candidate and test both conflicting expectations together. Reopen settled feedback only on new evidence.

After three attempts without information abandon the strategy. Allow one materially different rescue pivot within the same allowance, otherwise integrate or pause. Count only a reproduced defect removed, a reliable measured improvement or a newly excluded cause as progress. Planned repeated samples, separate batch items and finite flaky-test probes can continue. Separate fixes still cost attempts.

For a disputed count or evidence gap use [event format](references/events.md) and run [replay.py](scripts/replay.py) via Python 3.10+ on the full private history if available. Compare the output to the actual observations. Never start a fresh log to recover allowance.
