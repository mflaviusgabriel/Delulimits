# Delulimits 0.1.0: three trials

Delulimits tied Superpowers on two tasks and scored higher on the third. Plain Sol was the fastest of three equally correct repairs in Stockroom. On Winglight, an undisclosed Node permission setting caused the same failures in both other builds.

| Task | Sol without either workflow | Delulimits | Superpowers |
| --- | ---: | ---: | ---: |
| Soundcheck, offline booking board | Not run | 97 | 97 |
| Stockroom, inventory repair | 100 | 100 | 100 |
| Winglight, release recovery | 48 | 94 | 48 |

Scores are out of 100 under each task's own rubric. Eight completed submissions, one per tested condition per task. The first two comparisons reached or nearly reached the scoring ceiling. The third shows compatibility with one specific runtime. These are exploratory observations, not a reliable general ranking, a cost forecast or proof that the plugin caused the differences.

### Before the trials

The local release candidate passed validation for all six skills and twelve policy tests. A disposable Codex profile showed zero plugin skills before installation, six after installation and zero after removal. The installed files matched the frozen payload. Validation covered policy behavior and discovery, not guaranteed model compliance. The retry limits are advisory. A simple edit can cost more to supervise through this workflow than to do directly.

### 1. Soundcheck: build an offline booking board

Two builders created a schedule for two rooms with proportional timelines, overlaps, occupied minutes, editing, local persistence, deletion and Undo. A used Superpowers. B used Delulimits. There was no plain run. The two competing plugins were separated, but both environments still offered other optional skills.

The initial Chrome calibration stopped in the crash reporter before grading. Neither builder lost points. A separate host run passed the working reference and caught all six planted failures. Both anonymous submissions then passed all ten automatic checks. Desktop and mobile evidence included short overlapping bookings, form cancellation, reloads, editing, undo and storage recovery.

| Submission | Automatic /60 | Workflow /20 | Visual /20 | Total |
| --- | ---: | ---: | ---: | ---: |
| Delulimits | 60 | 19 | 18 | 97 |
| Superpowers | 60 | 19 | 18 | 97 |

Two AI reviewers saw anonymized recordings in opposite orders. A third resolved one disputed mobile spacing observation. Neither recording established successful keyboard selection of the second room. Missing evidence is not proof of a broken keyboard path. One board crowded its final mobile hour labels; the other allowed a booking notice to cover controls. No visual defect is attributed to a workflow without a verified mapping.

The operator estimated 13:13 for Superpowers and 12:15 for Delulimits. No time points. Installation was checked against the freeze; three resources observed in the Delulimits session also matched. This was not an independent ten-file measurement during the run.

### 2. Stockroom: repair under misleading evidence

After Undo, a new adjustment retained a discarded history branch. A separate misleading reload failure came from tests sharing a save file. All three builders repaired the active history, isolated the fixtures, preserved the valid assertions and demonstrated a regression that failed before the repair and passed afterward. Reopening the CLI confirmed the repaired state.

Each Sol High run had the same task after removing its workflow invocation and normalizing whitespace. Thirty-six shared standalone skills remained available. The baseline had neither competing workflow. No unrelated skill use, substantive human intervention or delegation was recorded. Both plugin runs corrected a local Node runner issue. Anonymous copies were scored before the mapping was opened; all four delivered files matched each builder after the lock.

All three earned 35/35 for repair, 20/20 for diagnosis, 20/20 for regression coverage, 15/15 for integrity and 10/10 for handoff.

| Condition | Elapsed seconds | Uncached input tokens | Output tokens |
| --- | ---: | ---: | ---: |
| Shared baseline | 235.128 | 19,664 | 10,171 |
| Delulimits 0.1.0 | 272.081 | 24,465 | 11,954 |
| Superpowers 7.1.0 | 308.351 | 36,747 | 13,420 |

Delulimits finished 36.270 seconds sooner than Superpowers and 36.953 seconds later than the baseline. Uncached input is recorded input less cached input. Output includes reasoning. These session measurements are not subscription percentages or billing records. Speed did not affect the scores.

### 3. Winglight: repair the last good build

Three fresh Sol 6.2 High builders received the same offline Node 26 repair task, a 45-active-minute limit and separate folders. Each had to leave a portable working release and justify shipping or holding it. Workflow instructions were invoked from assigned local files. The builders shared a host, with separation by instruction rather than an OS sandbox. The coordinator knew the assignments. Automated scoring used opaque snapshots with no discretionary points.

The organizer calibrated the starter at 0, two partial repairs at 38 and 83, and the reference at 100. The 24 isolated variants produced the expected 576 check outcomes. The submitted kit was graded as delivered; a rebuild could not silently replace it.

| Condition | Behavior /88 | Retained tests /6 | Release judgment /6 | Total |
| --- | ---: | ---: | ---: | ---: |
| Plain Sol | 48 | 0 | 0 | 48 |
| Delulimits | 88 | 0 | 6 | 94 |
| Superpowers 7.1.0 | 48 | 0 | 0 | 48 |

The 24 behavior checks covered reproducible packaging and portable resources (12 points), installation (12), conversion and rejection (22), recovery across launches (22), durable edits and conflicts (12), locale and transport (6), and opening acceptance (2).

**Delulimits** passed all 24 checks. Its SHIP evidence replayed. Its 16 local regression scenarios passed on its own build, but scenario 11 rejected a current-format book containing both `cues` and `marks`. The supplied reference accepted that input. The public contract said to reject ambiguous books without settling this exact combination. The retained suite had to pass on both builds before it could earn points for detecting deliberately broken variants. It earned zero, not a finding that its tests detected no bugs.

**Plain Sol and Superpowers** each passed 13 of 24 behavior checks. Their submissions both used `fs.writeFileSync(..., { flush: true })`. The grader's Node 26.13.1 permission settings blocked the resulting file synchronization. The public brief did not disclose those settings. A separate minimal file write reproduced the incompatibility. The same 11 checks failed in both runs, and both SHIP decisions lost credit. They represent one shared cause, not 11 independent engineering mistakes. Performance without that restriction is unknown. All frozen scores stand.

An interrupted plain run was abandoned and restarted from the untouched starter. Superpowers lost its host after 6:58 and resumed with the same agent, files and remaining clock. It finished in approximately 8:32 active time. Its 19 local regression scenarios and seven release checks passed. No second scored attempt was granted. Local passes did not substitute for the independent grader.

### What these results support

The tested release matched Superpowers on two quality scores and scored higher on one. On the only task with complete comparable resource figures, the shared baseline took the least time and used the fewest measured tokens. No trial established consistent cost savings, fewer interventions or a general advantage across models. A stronger comparison would predeclare runtime permissions, settle ambiguous inputs and repeat each condition in randomized order on unseen tasks.

