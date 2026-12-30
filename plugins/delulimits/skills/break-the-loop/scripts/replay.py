"""Replay observations without executing recorded actions."""
import json
import math
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def label(value):
    return isinstance(value, str) and bool(value.strip())


def count(value):
    return type(value) is int and value >= 0


def replay(log):
    require(isinstance(log, dict) and log.keys() <= {
        "required", "artifact", "events", "mode", "limit", "reviews"}, "invalid fields")
    required = log.get("required")
    artifact = log.get("artifact")
    events = log.get("events")
    mode = log.get("mode", "ship")
    limit, reviews = log.get("limit", 6), log.get("reviews", 2)
    require(isinstance(required, list) and required and all(map(label, required))
            and len(set(required)) == len(required), "name distinct required checks")
    require(label(artifact) and isinstance(events, list) and mode in ("ship", "push")
            and count(limit) and count(reviews), "invalid run")
    attempts = passes = elapsed = 0
    stopped = pivoted = target = False
    passed = set()
    failures = []
    blocked = set()
    for i, event in enumerate(events, 1):
        error = f"invalid or out-of-budget event {i}"
        require(isinstance(event, list) and not stopped and elapsed < 100, error)
        match event:
            case ["stop"]:
                stopped = True
            case ["elapsed", pct] if count(pct) and elapsed <= pct <= 100:
                elapsed = pct
            case ["resume", a, q] if i > 1 and count(a) and count(q) and (a, q) == (attempts, passes):
                pass
            case ["qa"] if passes < reviews:
                passes += 1
            case ["build", revision] if label(revision):
                artifact = revision
                passed.clear()
                target = False
            case ["check", name, revision, result, ran, ref] if (
                name in required and label(revision) and count(ran) and label(ref)
                and result in ("pass", "fail", "skipped", "blocked")):
                passed.discard(name)
                if revision == artifact and result == "pass" and ran:
                    passed.add(name)
                else:
                    target = False
            case ["target"] if mode == "push" and passed == set(required):
                target = True
            case ["sample", value] if type(value) in (float, int) and math.isfinite(value):
                pass
            case ["pivot"] if not pivoted and attempts < limit and elapsed < 80:
                pivoted = True
                failures.clear()
            case ["attempt", state, outcome] if label(state) and label(outcome):
                require(attempts < limit and elapsed < 80 and len(failures) < 3, error)
                attempts += 1
                passed.clear()
                target = False
                key = (state, outcome)
                require(key not in blocked, error)
                if outcome == "ok":
                    failures.clear()
                else:
                    if key in failures:
                        blocked.add(key)
                    failures.append(key)
            case _:
                raise ValueError(error)

    gaps = sorted(set(required) - passed)
    if stopped:
        action = "cancelled"
    elif elapsed == 100:
        action = "deadline"
    elif not gaps and (mode == "ship" or target):
        action = "ship"
    elif attempts >= limit or elapsed >= 80 or (pivoted and len(failures) >= 3):
        action = "integrate"
    elif len(failures) >= 3:
        action = "pivot"
    elif failures and failures[-1] in blocked:
        action = "diagnose"
    elif passes == reviews and reviews:
        action = "close-review"
    else:
        action = "continue"
    return dict(action=action, gaps=gaps, attempts=attempts, passes=passes,
                attempts_left=limit-attempts, reviews_left=reviews-passes)


if __name__ == "__main__":
    try:
        result = replay(json.load(sys.stdin))
    except (ValueError, OverflowError) as exc:
        sys.exit(f"Invalid record: {exc}")
    print(json.dumps(result))
    sys.exit(0 if result["action"] == "ship" else 2)
