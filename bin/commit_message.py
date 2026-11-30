#!/usr/bin/env python3
"""Write the nightly commit message from what actually changed.

The subject is one line; the body is the day's real movement — plays landed, lanes
re-cut, briefs and reports written — computed from the staged diff, never typed.
"""
import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from paths import ROOT  # noqa: E402


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True).stdout


def added_lines(path):
    out = git("diff", "--cached", "-U0", "--", path)
    return sum(1 for line in out.splitlines() if line.startswith("+") and not line.startswith("+++"))


def main():
    date = __import__("datetime").date.today().isoformat()
    status = git("diff", "--cached", "--name-status").splitlines()
    new_files = [l.split("\t", 1)[1] for l in status if l.startswith("A")]
    changed = [l.split("\t", 1)[1] for l in status if l.startswith("M")]

    # A brand-new export is not a day's movement: only a modified file has a diff.
    plays = added_lines("data/plays.csv") if "data/plays.csv" in changed else 0
    lane_rows = added_lines("data/lanes.csv") if "data/lanes.csv" in changed else 0
    plans = sorted({os.path.basename(p) for p in new_files if p.startswith("plans/")})
    reports = sorted({os.path.basename(p) for p in new_files if p.startswith("reports/")})
    covers = sorted({os.path.basename(p) for p in new_files if p.startswith("covers/")})
    lanes_cfg = [p for p in changed if p.endswith("tools/lanes.json")]

    bits = []
    if plays:
        bits.append(f"{plays} play{'s' if plays != 1 else ''}")
    if lane_rows:
        bits.append(f"{lane_rows} lane row{'s' if lane_rows != 1 else ''}")
    if lanes_cfg:
        bits.append("lane config")
    if plans:
        bits.append(f"{len(plans)} plan{'s' if len(plans) != 1 else ''}")
    if bits:
        subject = f"daily: {date} — {', '.join(bits)}"
    else:
        # No data movement: a manual change (a tool, the skill, a doc). Name what moved.
        names = [os.path.basename(p) for p in (new_files + changed)][:6]
        subject = f"record: {date} — " + ", ".join(names) + (" …" if len(new_files + changed) > 6 else "")

    body = []
    if reports:
        body.append("report: " + ", ".join(reports))
    if plans:
        body.append("plans: " + ", ".join(plans[:12]) + (" …" if len(plans) > 12 else ""))
    if covers:
        body.append("covers: " + ", ".join(covers))
    if lane_rows:
        # name the lanes whose membership moved, from the CSV diff itself
        out = git("diff", "--cached", "-U0", "--", "data/lanes.csv")
        lanes = Counter(m.group(1) for m in re.finditer(r"^\+([A-Za-z][\w -]*),", out, re.M))
        if lanes:
            body.append("lanes touched: " + ", ".join(f"{k} ({v})" for k, v in lanes.most_common()))
    if not body:
        body.append("changed: " + ", ".join(new_files + changed)[:400])

    print(subject)
    print()
    for line in body:
        print(line)


if __name__ == "__main__":
    main()
