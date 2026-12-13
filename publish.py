#!/usr/bin/env python3
"""Publish fresh live data (from the localhost storyboard server) to this repo's data.json and push."""
import json, subprocess, sys, urllib.request, datetime, pathlib
HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE / "publish.log"

def log(msg):
    line = f"{datetime.datetime.utcnow().isoformat()}Z {msg}"
    print(line)
    try:
        with open(LOG, "a") as f: f.write(line + "\n")
    except Exception:
        pass

def sh(*args):
    return subprocess.run(list(args), cwd=HERE, capture_output=True, text=True, timeout=180)

def main():
    try:
        data = json.load(urllib.request.urlopen("http://127.0.0.1:18765/data.json", timeout=15))
    except Exception as e:
        log(f"FETCH_FAIL {type(e).__name__}: {e}")
        return 1
    out = HERE / "data.json"
    text = json.dumps(data, indent=1, sort_keys=True)
    if out.exists() and out.read_text() == text:
        log("UNCHANGED skip")
        return 0
    out.write_text(text)
    r = sh("git", "add", "data.json")
    if r.returncode != 0:
        log("GIT_ADD_FAIL " + r.stderr[-300:]); return 1
    r = sh("git", "diff", "--cached", "--quiet")
    if r.returncode == 0:
        log("NO_CHANGES skip"); return 0
    stamp = data.get("now", datetime.datetime.utcnow().isoformat() + "Z")
    r = sh("git", "commit", "-m", f"live update {stamp}")
    if r.returncode != 0:
        log("GIT_COMMIT_FAIL " + (r.stderr + r.stdout)[-300:]); return 1
    r = sh("git", "push", "origin", "HEAD")
    if r.returncode != 0:
        log("GIT_PUSH_FAIL " + (r.stderr + r.stdout)[-500:]); return 1
    log(f"PUSHED {stamp}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
