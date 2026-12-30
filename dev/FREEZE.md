# Delulimits 0.1.0 · LOCAL FREEZE PASS

2026-12-29 · Windows · Codex CLI 0.179.0 · Python 3.12 · PyYAML 6.0.3

**Candidate** `341c3923b31b8889c65f96d2c1efaf5e0a13333566e2d18286bdd06391efffda`

SHA-256 of [SHA256SUMS](SHA256SUMS), sorted by plugin-relative path. Each UTF-8 line is the lowercase file SHA-256, two spaces, slash path and LF. The ten files under plugins/delulimits alone constitute the payload. Separate catalog SHA-256 is `a9574aaec870ed4d25911b49083a5fe0f629ae5d6507b65cf98c1105c3c9603c`. Keep original line endings.

## Decision

Keep six entry points. Ownership, aggressive optimization, stalled work, readiness, adversarial review and interrupted integration each have a standalone request in [cases](cases.md). Readiness needs coverage of every claim. Adversarial review can be read-only and seek counterexamples. Combining them risks unexpected edits or unnecessary review. Share limits through one reference and keep the replay optional. No universal launcher, mandatory plan, worker pool, server, hook, duplicate manifest or personal installation. These choices await behavioral evidence. [Source comparisons and proposed falsifiers](study.md).

Codex returned these enabled names in the disposable profile:

- delulimits:delulimits
- delulimits:push-limits
- delulimits:break-the-loop
- delulimits:prove-delivery
- delulimits:strict-qa
- delulimits:finish-the-handoff

Example for later use — `$delulimits:prove-delivery Check the final export from a clean start and report gaps. No edits.` See [activation and removal](../README.md).

## Evidence on the candidate

Run from the root with the native Codex path in CODEX_EXE and PyYAML available. The local run used cached PyYAML and an existing interpreter because the default Python alias was unavailable.

| Check | Observed |
|---|---|
| `python -B dev/verify.py --codex` | Clean copy. Skill Creator quick_validate.py validate_skill passed 6/6. Parsed manifests, unique descriptions and names, all three relative resources, exact file allowlist and basic sensitive-path and credential scan passed. |
| Same verifier, CLI round trip | Catalog available before installation. Codex App Server skills/list returned 0 → 6 → 0 Delulimits skills before add, after add and after remove. Installed bytes matched source. No enabled Superpowers, Ponytail or ECC namespaces. Child processes waited, lock released and temporary profile removed. |
| `python -B -m unittest discover -s dev` (also run by verifier) | 12 test methods with table-driven variants. Covered productive batch and Push continuation, Ship, cancellation, caps, time reserve, repeated failure, A/B/A, pivot, resume, QA including a clean pass, stale and missing proof, zero tests and incorrect fast output. |
| Replay stdin via verifier | Documented example exit 0, broken output exit 2, malformed record exit 1. These check supplied observations only. |

## Development record and residual risk

Before implementation, [30 prompt probes](cases.md) and [initial replay expectations](test_policy.py) were frozen. SHA-256 prefixes 31e1dbcdc9f98e9f and bcf5a116059cbe7b. Initial missing-helper assertion failed. Later [edge cases](test_policy_edges.py) exposed three false acceptances — a first-event resume, retained proof after repair and a retained stretch target after failure. Corrected and retested. Verification tooling also exposed a Windows open-lock cleanup error, premature protocol shutdown and transient profile contention. Closed handles, awaited protocol replies and bounded cleanup retries resolved them.

Self-review only. The tiny edit probe expects only “the” with no files. The 1000 ms example implies 10x observed and at most 125x under the stated 8 ms floor. These are expected decisions, not observed model traces. No fresh-model allowance, so no plain behavioral baseline, explicit invocation, implicit routing, desktop visual check or comparative outcome. No independent forward-test or competition. No quantified supervision or token savings.

The strongest reason to disable this is needless overhead on short work, especially if a second workflow already handles verification. Even a valid replay cannot verify truth, recover omitted history or enforce a deadline. The advisory counts may stop a promising search early. No personal configuration changes, public release, license selection or trial task.
