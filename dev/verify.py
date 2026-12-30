"""Run from repository root with Python 3.11+, PyYAML and Skill Creator."""
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timezone

import yaml

root = Path.cwd()
package = Path("plugins/delulimits")
catalog = Path(".agents/plugins/marketplace.json")
helper = Path("skills/break-the-loop/scripts/replay.py")
validator = Path.home()/".codex/skills/.system/skill-creator/scripts/quick_validate.py"
names = "delulimits push-limits prove-delivery break-the-loop strict-qa finish-the-handoff".split()
expected = {"plugin.json", helper.as_posix(), "skills/break-the-loop/references/limits.md",
            "skills/break-the-loop/references/events.md", *(f"skills/{n}/SKILL.md" for n in names)}


def execute(command, env=None, data=""):
    with subprocess.Popen(command, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, encoding="utf-8") as child:
        print(child.pid, command[0], command[1:3], datetime.now(timezone.utc))
        try:
            out, err = child.communicate(data, timeout=25)
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()
        if child.returncode and command[0] != sys.executable:
            print(err[:500])
        return child.returncode, out


def host(tmp):
    home = Path(tmp)/"profile"
    home.mkdir()
    env = dict(os.environ, CODEX_HOME=str(home), HOME=str(home), USERPROFILE=str(home))
    exe = os.environ["CODEX_EXE"]
    plugin = "delulimits@delulimits-local"

    def cli(*args):
        code, out = execute([exe, "plugin", *args, "--json"], env)
        assert not code, out
        return json.loads(out)

    def discovered():
        messages = [
            {"id":1, "method":"initialize", "params":{"clientInfo":{"name":"local_check","version":"1"}}},
            {"method":"initialized"},
            {"id":2, "method":"skills/list", "params":{"cwds":[tmp],"forceReload":True}},
        ]
        from threading import Timer
        with subprocess.Popen([exe,"app-server"], env=env, stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8") as server:
            print(server.pid, exe, "skills/list", datetime.now(timezone.utc))
            timer = Timer(20, server.kill)
            timer.start()
            try:
                for message in messages:
                    print(json.dumps(message), file=server.stdin, flush=True)
                    if "id" in message:
                        reply = next(r for r in map(json.loads, server.stdout) if r.get("id")==message["id"])
                        assert "result" in reply, reply.get("error")
            finally:
                server.stdin.close()
                server.wait()
                timer.cancel()
        item, = reply["result"]["data"]
        assert not any(s["enabled"] and s["name"].split(":")[0] in
                       {"superpowers", "ponytail", "ecc"} for s in item["skills"])
        selected = [s for s in item["skills"] if "delulimits-local" in str(s)]
        print("Discovered", [s["name"] for s in selected])
        return {s["name"].split(":")[-1] for s in selected if s["enabled"]}

    assert cli("marketplace","add",".")["marketplaceName"] == "delulimits-local"
    entry, = cli("list","--available","-m","delulimits-local")["available"]
    assert entry["pluginId"] == plugin and not entry["installed"]
    assert discovered() == set()
    installed = Path(cli("add",plugin)["installedPath"])
    assert installed.resolve().is_relative_to(home.resolve())
    assert fingerprint(installed) == fingerprint()
    entry, = cli("list","-m","delulimits-local")["installed"]
    assert entry["enabled"] and entry["version"] == "0.1.0"
    assert discovered() == set(names)
    cli("remove",plugin)
    assert discovered() == set()


def fingerprint(base=package):
    files = sorted(p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file())
    assert set(files) == expected, set(files) ^ expected
    return "".join(f"{hashlib.sha256((base/p).read_bytes()).hexdigest()}  {p}\n" for p in files)


def check():
    listing, = json.loads(catalog.read_text())["plugins"]
    assert listing["source"] == {"source":"local", "path":"./plugins/delulimits"}
    manifest = json.loads((package/"plugin.json").read_text())
    assert manifest["name"] == listing["name"] == "delulimits"
    assert manifest["version"] == "0.1.0"
    marketplace = json.loads((root/".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    plugin, = marketplace["plugins"]
    assert marketplace["name"] == plugin["name"] == manifest["name"]
    assert plugin["source"] == listing["source"]["path"]
    assert plugin["version"] == manifest["version"]
    assert manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert len(manifest["extensions"]["com.openai"]["interface"]["shortDescription"]) <= 30
    validate = runpy.run_path(str(validator))["validate_skill"]
    descriptions = set()
    for n in names:
        folder = package/"skills"/n
        valid, reason = validate(folder)
        assert valid, (n, reason)
        data = yaml.safe_load((folder/"SKILL.md").read_text().split("---", 2)[1])
        assert data["name"] == n and isinstance(data["description"], str) and data["description"].strip()
        descriptions.add(data["description"])
    assert len(descriptions) == len(names)
    links = set()
    for p in [catalog, *(package/f for f in expected)]:
        raw = p.read_text(encoding="utf-8")
        assert not re.search(r"(?i)[a-z]:[\\/](?!/)|/Users/|/home/|BEGIN .*PRIVATE KEY|sk-[\w-]{20,}", raw), p
        if p.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", raw):
                dest = (p.parent/link).resolve()
                assert dest.is_file() and dest.is_relative_to(package.resolve()), link
                links.add(dest.relative_to(package.resolve()).as_posix())
    assert expected - links == {"plugin.json", *(f"skills/{n}/SKILL.md" for n in names)}
    print("6 valid skills, 3 linked resources, exact payload")
    suite = unittest.defaultTestLoader.discover(str(root/"dev"), "test_policy*.py")
    assert suite.countTestCases() >= 12
    assert unittest.TextTestRunner().run(suite).wasSuccessful()
    example = (package/helper.parent.parent/"references/events.md").read_text().split("```")[1][4:]
    for data, code in [(example, 0), (example.replace('"pass"', '"fail"'), 2), ("{}", 1)]:
        actual, out = execute([sys.executable,"-B",package/helper], data=data)
        assert actual == code, out
    print("CLI example, broken and invalid inputs passed")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O")
    for p in [package, *package.rglob("*"), catalog]:
        assert not p.is_symlink() and (not hasattr(p,"is_junction") or not p.is_junction()), p
    snapshot = fingerprint()
    print(snapshot, "SHA256", hashlib.sha256(snapshot.encode()).hexdigest())
    frozen = root/"dev/SHA256SUMS"
    if frozen.exists():
        assert snapshot == frozen.read_bytes().decode(), "snapshot changed"
    lock = root/"dev/.verify.lock"
    lock.open("x").close()
    try:
        from contextlib import chdir
        scratch = tempfile.TemporaryDirectory()
        tmp = scratch.name
        try:
            with chdir(tmp):
                shutil.copytree(root/package, Path(tmp)/package)
                (Path(tmp)/catalog.parent).mkdir(parents=True)
                shutil.copy2(root/catalog, Path(tmp)/catalog)

                print(os.getpid(), sys.executable, root, getpass.getuser(),
                      datetime.now(timezone.utc), "clean verification")
                check()
                assert fingerprint() == snapshot
                if "--codex" in sys.argv:
                    host(tmp)
        finally:
            for delay in (0, .1, .3, 1, 2):
                time.sleep(delay)
                try:
                    scratch.cleanup()
                    break
                except PermissionError:
                    if delay == 2:
                        raise
    finally:
        lock.unlink()
    assert fingerprint() == snapshot
    print("Verified unchanged snapshot and removed scratch profile")
