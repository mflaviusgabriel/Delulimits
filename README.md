![Delulimits — Give your coding agent a stopping rule.](docs/banner.svg)

**[Codex](#codex) · [Claude Code](#claude-code) · [OpenCode](#opencode-and-cursor) · [Cursor](#opencode-and-cursor) · [OpenRouter setup](#openrouter) · [Trial results](#trial-results)**

# Delulimits

**The tests passed. Then your agent rebuilt the package. Would you ship it?**

Delulimits gives coding agents six skills for deciding what to try next, when to stop, and what counts as proof. Ask for a faster importer, a stubborn bug fix or a release review. Set the budget once. The agent should keep the best version it can verify and tell you what still needs work.

## Try the release check

Here’s what the included replay tool does with two example histories. Only the last line changes the decision.

```text
Build 41   reload passed, 3 checks
Build 42   repacked                   →  continue   missing: reload
Build 42   reload passed, 3 checks    →  ship       no gaps
```

<details>
<summary><strong>Run it offline</strong> · Python 3.10+, no model or API key</summary>

From the repository root in Bash or PowerShell, run each command separately.

```sh
cat docs/repacked.json | python -B plugins/delulimits/skills/break-the-loop/scripts/replay.py
cat docs/verified.json | python -B plugins/delulimits/skills/break-the-loop/scripts/replay.py
```

The [first record](docs/repacked.json) exits with code 2. The [second](docs/verified.json) exits with 0. Try replacing the final count of 3 with 0. The gap comes back even if the result still says `pass`.

The [replay tool](plugins/delulimits/skills/break-the-loop/references/events.md) checks the history you supply. It cannot authenticate reports, supervise an agent or authorize a release.

</details>

## Install

Choose one method per project. All six skills share the same [retry rules](plugins/delulimits/skills/break-the-loop/references/limits.md). Keep them together, then invoke just the one you need.

### Codex

```sh
codex plugin marketplace add mflaviusgabriel/Delulimits
codex plugin add delulimits@delulimits-local
codex plugin list -m delulimits-local --json
```

Look for `0.1.0` and `"enabled": true`. In Codex Desktop, use the same profile, open a fresh chat and type `$` to find the six skills. If the plugin is already installed but disabled, enable it in Plugins first.

> $delulimits:prove-delivery Build 41 passed reload. We repacked build 42 with a new config. CI exited successfully but ran zero tests. Can we ship? Review only.

### Claude Code

```sh
claude plugin install delulimits --marketplace mflaviusgabriel/Delulimits
claude plugin details delulimits@delulimits
```

Start a fresh Claude Code session. Use the marketplace on `main`. The original v0.1.0 tag predates the Claude Code catalog.

> /delulimits:prove-delivery Build 41 passed reload. We repacked build 42 with a new config. CI exited successfully but ran zero tests. Can we ship? Review only.

### OpenCode and Cursor

From your project root, check for [name conflicts](#what-it-does) in `.agents/skills/` first. Run **one** command. The two installers use the same project directory and `-y` accepts the install without prompting.

```sh
npx skills@1.13.1 add mflaviusgabriel/Delulimits --skill '*' -a opencode -y
```

```sh
npx skills@1.13.1 add mflaviusgabriel/Delulimits --skill '*' -a cursor -y
```

Reopen the project and ask the agent to load the skill by name.

> Use the prove-delivery skill. Build 41 passed reload. We repacked build 42 with a new config. CI exited successfully but ran zero tests. Can we ship? Review only.

### OpenRouter

Install the skills in OpenCode. In `/connect` choose OpenRouter and enter your key privately. Use `/models` to pick a model that supports tools. [OpenRouter supplies the model](https://openrouter.ai/docs/cookbook/coding-agents/opencode-integration). [OpenCode loads the skills](https://opencode.ai/docs/skills/).

**What to look for in the first answer** · The agent should ask for a reload check on build 42 with a positive executed count. A clean exit alone leaves the release unverified.

[Installation checks, manual setup and removal](docs/INSTALL.md)

## What it does

**Ship** finishes a defined job and checks the result a user will receive. **Push** starts with a baseline and spends a fixed number of attempts on a measurable improvement. For a typo, skip both.

| When you catch yourself saying… | Pick this skill |
| --- | --- |
| “Here’s the plan. Take it all the way through delivery.” | [delulimits](plugins/delulimits/skills/delulimits/SKILL.md) |
| “Can we cut import time in half without losing rows?” | [push-limits](plugins/delulimits/skills/push-limits/SKILL.md) |
| “That’s the third time you’ve tried the same fix.” | [break-the-loop](plugins/delulimits/skills/break-the-loop/SKILL.md) |
| “Did you test the archive I’m about to send?” | [prove-delivery](plugins/delulimits/skills/prove-delivery/SKILL.md) |
| “Find a reproducible defect. Leave the code alone.” | [strict-qa](plugins/delulimits/skills/strict-qa/SKILL.md) |
| “Two agents finished their parts. Does it work together?” | [finish-the-handoff](plugins/delulimits/skills/finish-the-handoff/SKILL.md) |

The default budget is **six material attempts and two QA passes** across the whole job, including delegated work. With a time budget, the agent reserves the last 20% for integration and checks. These are instructions the agent follows voluntarily. They cannot enforce a hard limit.

**Try a stretch goal** in a project with an existing benchmark.

> Use push-limits to halve CSV import time. Keep row order, validation errors and peak memory within current limits. Try up to four approaches. Compare repeated timings, verify the exported rows and keep the fastest version that passes.

## Trial results

**Delulimits tied Superpowers twice and scored higher once.** On Winglight, an undisclosed Node permission setting blocked file synchronization in both other submissions. That single incompatibility accounts for the same 11 failed checks in each. Their scores without the restriction are unknown.

| Task | Sol without either workflow | Delulimits | Superpowers |
| --- | ---: | ---: | ---: |
| Soundcheck · booking board | Not run | 97 | 97 |
| Stockroom · inventory repair | 100 | 100 | 100 |
| Winglight · release recovery | 48 | 94 | 48 |

Each task had its own 100-point rubric and one submission per condition. Plain Sol finished Stockroom fastest and used the fewest measured tokens. These results cannot establish a general ranking or predict performance on another host. [Read the full evaluation](docs/TRIALS.md).

## Inspect the release

The catalogs point to the same [six skills](plugins/delulimits/skills) frozen for v0.1.0. [Verify the package](docs/INSTALL.md#verify-the-package) or inspect the [checksums](dev/SHA256SUMS), [freeze report](dev/FREEZE.md), [design sources](dev/study.md), [development probes](dev/cases.md) and [changelog](CHANGELOG.md).

[Report a case where the agent stopped too early or kept going too long](https://github.com/mflaviusgabriel/Delulimits/issues/new). Include the host, skill, budget and smallest safe example. Leave private code and credentials out.

No license has been selected.
