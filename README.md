# Delulimits 0.1.0

**Delulimits tied Superpowers twice and scored higher once** in three exploratory trials. On Winglight, the grader used an undisclosed Node permission setting that blocked file synchronization in both other submissions. That one incompatibility accounts for the same 11 failed checks in each. How they would score without the restriction is unknown.

| Task | Sol without either workflow | Delulimits | Superpowers |
| --- | ---: | ---: | ---: |
| Soundcheck · booking board | Not run | 97 | 97 |
| Stockroom · inventory repair | 100 | 100 | 100 |
| Winglight · release recovery | 48 | 94 | 48 |

Each task had its own 100-point rubric and one submission per condition. Plain Sol completed Stockroom fastest and used the fewest measured tokens. These results cannot establish a general ranking or consistent savings. [Read the full evaluation](docs/TRIALS.md) for the methods, limitations and retained-test results.

## What it does

Delulimits is a skills-only Codex plugin for handing off substantial work. **Ship** finishes the requested job, checks the result as a user would and stops. **Push** pursues a measurable improvement while protecting behavior and keeping the best verified version.

For a typo, a quick explanation or a straightforward edit, skip the workflow. For a larger job, choose the skill that fits. The six skills work independently.

| Pick this skill | When you need to… |
| --- | --- |
| [delulimits](plugins/delulimits/skills/delulimits/SKILL.md) | Take a job from an existing plan to a verified deliverable. |
| [push-limits](plugins/delulimits/skills/push-limits/SKILL.md) | Measure a baseline and compare ways to meet a stretch target. |
| [break-the-loop](plugins/delulimits/skills/break-the-loop/SKILL.md) | Decide what to investigate when fixes repeat or undo each other. |
| [prove-delivery](plugins/delulimits/skills/prove-delivery/SKILL.md) | Check whether the package users receive supports each release claim. |
| [strict-qa](plugins/delulimits/skills/strict-qa/SKILL.md) | Challenge a finished result and report reproducible defects without editing it. |
| [finish-the-handoff](plugins/delulimits/skills/finish-the-handoff/SKILL.md) | Resume interrupted work or verify that several contributions work together. |

## Install and try it

Verified on Windows with Codex CLI 0.179.0. Clone the repository and keep the checkout available as the [local marketplace](.agents/plugins/marketplace.json). Install in the Codex profile where you want these skills available.

```sh
git clone https://github.com/mflaviusgabriel/Delulimits.git
cd Delulimits
codex plugin marketplace add .
codex plugin add delulimits@delulimits-local
codex plugin list -m delulimits-local --json
```

Check that the listing reports version `0.1.0` and that the plugin is enabled. In a fresh chat, type `$` and select a skill. For example, in a project with an existing importer and benchmark:

> $delulimits:push-limits Aim to halve CSV import time on the existing benchmark. Keep row order, validation errors and memory usage within the current limits. Try up to four approaches. Report repeated timings and verify the exported rows.

To remove the plugin from that profile, run the following command and open a fresh chat.

```sh
codex plugin remove delulimits@delulimits-local
```

A disposable profile exposed zero Delulimits skills before installation, six after installation and zero after removal.

## Limits and verification

The [shared defaults](plugins/delulimits/skills/break-the-loop/references/limits.md) allow six material attempts and two QA passes across the job. With a time budget, reserve the final 20% for integration and checks. These limits are advisory. The optional [event replay](plugins/delulimits/skills/break-the-loop/references/events.md) uses Python 3.10+ and checks supplied records. It cannot authenticate evidence or interrupt an agent.

Run the policy suite with `python -B -m unittest discover -s dev`. For package verification, use Python 3.11+, PyYAML and the default Codex Skill Creator installation. Run `python -B dev/verify.py` from the repository root. Set `CODEX_EXE` to the native Codex executable and add `--codex` to include installation, discovery and removal in a temporary profile.

The [original freeze report](dev/FREEZE.md) records the pre-trial candidate. The [changelog](CHANGELOG.md) links the subsequent results. See the [design sources](dev/study.md) and [development probes](dev/cases.md) for the decisions behind the workflow.

No license has been selected.
