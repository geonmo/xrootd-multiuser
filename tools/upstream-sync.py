#!/usr/bin/env python3
"""Report upstream issues/PRs and commits that UPSTREAM.md does not account for.

Usage: tools/upstream-sync.py [--repo owner/name]

Lists:
  * upstream issues/PRs created or updated after the "merged through" commit
    date that are missing from UPSTREAM.md,
  * listed items whose upstream state (open/closed/merged) changed,
  * upstream commits not yet merged into the current branch.

Uses `gh api` when available, otherwise the anonymous GitHub REST API.
Only reads; it never changes UPSTREAM.md or the repository.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACK = os.path.join(ROOT, "UPSTREAM.md")


def api(path):
    if shutil.which("gh"):
        out = subprocess.run(["gh", "api", "-X", "GET", path],
                             check=True, capture_output=True, text=True).stdout
        return json.loads(out)
    req = urllib.request.Request("https://api.github.com/" + path,
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "upstream-sync"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def search(repo, kind):
    items, page = [], 1
    while True:
        q = f"repo:{repo}+is:{kind}"
        res = api(f"search/issues?q={q}&per_page=100&page={page}")
        items += res["items"]
        if len(items) >= res["total_count"] or not res["items"]:
            return items
        page += 1


def upstream_state(item):
    if "pull_request" in item and item["pull_request"].get("merged_at"):
        return "merged"
    return item["state"]


def tracked():
    """Return {(section, number): upstream_state} from UPSTREAM.md."""
    rows, section = {}, None
    for line in open(TRACK, encoding="utf-8"):
        if line.startswith("## Issues"):
            section = "issue"
        elif line.startswith("## Pull requests"):
            section = "pr"
        m = re.match(r"\|\s*#(\d+)\s*\|\s*([a-z]+)\s*\|", line)
        if m and section:
            rows[(section, int(m.group(1)))] = m.group(2)
    return rows


def merged_through():
    m = re.search(r"merged into this fork through: `([0-9a-f]+)`",
                  open(TRACK, encoding="utf-8").read())
    return m.group(1) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="opensciencegrid/xrootd-multiuser")
    args = ap.parse_args()

    rows = tracked()
    base = merged_through()
    since = None
    if base:
        since = subprocess.run(["git", "-C", ROOT, "show", "-s", "--format=%cI", base],
                               capture_output=True, text=True).stdout.strip()[:10] or None

    found = False
    for kind, section in (("issue", "issue"), ("pr", "pr")):
        for it in sorted(search(args.repo, kind), key=lambda i: i["number"]):
            key = (section, it["number"])
            state = upstream_state(it)
            label = f"{'PR' if section == 'pr' else 'issue'} #{it['number']}"
            if key in rows:
                if rows[key] != state:
                    found = True
                    print(f"CHANGED  {label}: {rows[key]} -> {state}  {it['title']}")
            elif it["state"] == "open" or (since and it["updated_at"][:10] >= since):
                found = True
                print(f"NEW      {label} [{state}] {it['created_at'][:10]} "
                      f"{it['user']['login']}: {it['title']}")
                print(f"         {it['html_url']}")

    url = f"https://github.com/{args.repo}"
    subprocess.run(["git", "-C", ROOT, "fetch", "-q", url,
                    "+refs/heads/master:refs/remotes/upstream-sync/master"], check=False)
    log = subprocess.run(["git", "-C", ROOT, "log", "--oneline", "--no-merges",
                          "HEAD..refs/remotes/upstream-sync/master"],
                         capture_output=True, text=True).stdout.strip()
    if log:
        found = True
        print("\nUpstream commits not merged into this branch:")
        print("\n".join("  " + l for l in log.splitlines()))

    if not found:
        print("Nothing new upstream.")


if __name__ == "__main__":
    sys.exit(main())
