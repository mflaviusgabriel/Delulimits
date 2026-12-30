# Installation checks

Start with the [install commands](../README.md#install). The two native catalogs use [one plugin directory](../plugins/delulimits). The portable install copies its six skill directories and three supporting files. You can read every instruction before installing.

## What was checked on Windows

| Host | Evidence | What remains to check on your machine |
| --- | --- | --- |
| [Codex](https://developers.openai.com/plugins/build/plugins) CLI 0.179.0 | Temporary profile exposed zero, six, then zero enabled skills across install and removal. All ten installed files matched the freeze. | Check the Desktop profile and project settings in a fresh chat. |
| [Claude Code](https://code.claude.com/docs/en/plugins/install) 2.1.325 | Strict catalog validation, local installation, six listed skills, ten matching files and removal. | Confirm slash commands in a new session. |
| [OpenCode](https://opencode.ai/docs/skills/) 1.19.6 | Offline `opencode debug skill` found zero, six, then zero skills with the manual project install below. | Check discovery in your own project, including any skill permissions. |
| OpenCode and Cursor via [Skills CLI](https://github.com/vercel-labs/skills) 1.13.1 | Both installer targets placed nine matching files in `.agents/skills/` and removed all six skills. | Check host discovery for this shared path. Cursor itself was not run. |
| [OpenRouter through OpenCode](https://openrouter.ai/docs/cookbook/coding-agents/opencode-integration) | Provider setup follows the documentation. | Confirm model access, pricing and skill tool use before a real task. |

These checks cover packaging and discovery. No new model trials were run. The [original results](TRIALS.md) apply only to the configurations described there.

## Manual setup

Clone the repository if you prefer to inspect a local copy. For a fixed snapshot of the original skills, use `git checkout v0.1.0` in that fresh clone. Stay on `main` for the Claude Code catalog and replay examples.

```sh
git clone https://github.com/mflaviusgabriel/Delulimits.git
cd Delulimits
```

**Codex** · From that checkout, run `codex plugin marketplace add .` and then `codex plugin add delulimits@delulimits-local`. Keep the checkout in place. If the marketplace is already registered, inspect `codex plugin list -m delulimits-local --json` before adding it again.

**OpenCode** · Copy all six folders directly from [plugins/delulimits/skills](../plugins/delulimits/skills) into `.opencode/skills/` in the target project. Stop if a folder already exists with the same name. The result should include `.opencode/skills/prove-delivery/SKILL.md` and `.opencode/skills/break-the-loop/references/limits.md`. Run `opencode debug skill` from the target project and compare the names to [the list](../README.md#what-it-does).

## Removal

Use only the commands for the method you used. Remove a marketplace only if you no longer need it. Start a fresh session afterward.

**Codex**

```sh
codex plugin remove delulimits@delulimits-local
codex plugin marketplace remove delulimits-local
```

**Claude Code**

```sh
claude plugin uninstall delulimits@delulimits
claude plugin marketplace remove delulimits
```

**Skills CLI** · Run this in the original project. Replace `opencode` with `cursor` if you used the Cursor target. Removal affects other agents that read those same folders. Empty directories and `skills-lock.json` can remain.

```sh
npx skills@1.13.1 remove mflaviusgabriel/Delulimits -a opencode -y
```

**Manual copy** · Remove only the six directories you added, after checking for local edits.

## Verify the package

From the repository root, run `python -B -m unittest discover -s dev` for policy tests. For package verification use Python 3.11+, PyYAML and the default Codex Skill Creator installation. Run `python -B dev/verify.py` without optimization. Set `CODEX_EXE` to the native Codex executable and add `--codex` for a temporary profile install, discovery and removal check.

The [manifest](../dev/SHA256SUMS) covers the original ten plugin files. Its SHA-256 is `341c3923b31b8889c65f96d2c1efaf5e0a13333566e2d18286bdd06391efffda`. The host catalogs and examples sit outside that payload.
