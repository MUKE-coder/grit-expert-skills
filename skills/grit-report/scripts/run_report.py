#!/usr/bin/env python3
"""Report on how the experts performed, from evidence rather than from memory.

There are two sources and they answer different questions.

``.grit/run-log.md`` is what the router wrote down: the phase, the task, how
many issues were filed, and how the run ended. Nothing else knows those.

The token state written by ``grit-tokens`` is what the transcripts show:
which expert was invoked, which files it changed, which checks it ran, and how
many questions it asked. Nothing was asked to remember any of it.

Where the two disagree is the most useful line in the report. A run logged as
verified whose transcript holds no check is not an accusation; it is a row to
go and look at, and it is the only way the verification rate means anything.
An agent asked whether it verified will say yes, because it believes it did.

Nothing here estimates. A figure that is not in one of the two sources is
reported as unknown and never as zero: see UNKNOWN below, which exists because
the first version of this script quietly scored an unparsed outcome as a pass.

Usage:

    python run_report.py                      # this project
    python run_report.py --project D:/PROJECTS/RENANT
    python run_report.py --portfolio D:/PROJECTS   # every project under it
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from collections import Counter, defaultdict

# --------------------------------------------------------------- the outcomes
#
# Five, not three, and the fifth is the one that was missing.
#
# The log's own column said done / blocked / handed back, but what projects
# actually write in it is "done, frontend build unverified" and "done, one
# finding left open". Those are not done, and counting them as done is how a
# verification rate reaches 100 percent while two runs were never verified.
#
# Borrowed from StackBench's grading, which separates `passed`, `failed`,
# `blocked`, `inconclusive` and `harness_failure`, and only counts `passed`.
# The rule that makes it work is the one about denominators further down.
PASSED = "passed"              # done, and verified
FAILED = "failed"              # attempted, and it did not work
BLOCKED = "blocked"            # a prerequisite stopped it. Not the expert's doing
INCONCLUSIVE = "inconclusive"  # done, and the verification could not be run
HANDED_BACK = "handed back"    # not this expert's work, so the routing was wrong
UNKNOWN = "unknown"            # the cell did not parse. Never counted as any of the above

ORDER = [PASSED, INCONCLUSIVE, FAILED, BLOCKED, HANDED_BACK, UNKNOWN]

# Phrases that demote a "done". Matched on the whole cell, lowercased.
#
# Deliberately literal. A looser rule would read "verified against real
# Postgres" as unverified because it contains the word, and a parser that
# mis-scores in the direction of failure is as useless as one that mis-scores
# in the direction of success.
NOT_VERIFIED = (
    "unverified",
    "could not verify",
    "not verified",
    "verification blocked",
    "blocked by a dns",
    "build blocked",
)


def classify(cell: str) -> str:
    """One Outcome cell to one of the five, or UNKNOWN.

    Order matters: a cell that both says handed back and says unverified is a
    routing failure first, because that is the number the router has to act on.
    """
    text = (cell or "").strip().lower()
    if not text:
        return UNKNOWN
    if text.startswith("handed back") or "handed back" in text:
        return HANDED_BACK
    if text.startswith("blocked"):
        return BLOCKED
    if text.startswith("failed") or text.startswith("abandoned"):
        return FAILED
    if text.startswith("done") or text.startswith("passed"):
        for mark in NOT_VERIFIED:
            if mark in text:
                return INCONCLUSIVE
        return PASSED
    return UNKNOWN


# ------------------------------------------------------------- the run log
ROW = re.compile(r"^\s*\|(?P<cells>.+)\|\s*$")


def read_log(path: str) -> list:
    """Parse .grit/run-log.md into rows.

    Tolerant on purpose. The log is written by hand into a markdown table, so
    a column can be missing and a row can carry a pipe inside a command. A row
    that cannot be read is returned with `parsed: False` and counted, rather
    than dropped: a silently skipped row is a run that never happened as far as
    the report is concerned.
    """
    if not os.path.exists(path):
        return []
    rows = []
    for line in io.open(path, encoding="utf-8", errors="replace"):
        m = ROW.match(line)
        if not m:
            continue
        cells = [c.strip() for c in m.group("cells").split("|")]
        if not cells or cells[0].lower() in ("when", ""):
            continue
        if set("".join(cells)) <= set("-: "):   # the header rule
            continue
        row = {"parsed": len(cells) >= 9, "cells": cells}
        if row["parsed"]:
            (row["when"], row["phase"], row["expert"], row["task"], row["files"],
             row["verified"], row["asked"], row["filed"], row["outcome"]) = cells[:9]
            row["result"] = classify(row["outcome"])
            row["claims_check"] = bool(row["verified"]) and row["verified"].lower() not in (
                "n/a", "none", "-", "na")
        rows.append(row)
    return rows


# ------------------------------------------------------- the transcript state
def read_state(path: str) -> dict:
    if not os.path.exists(path):
        return {}
    try:
        return json.load(io.open(path, encoding="utf-8"))
    except Exception as exc:                       # a half-written state file
        print("could not read %s: %s" % (path, exc), file=sys.stderr)
        return {}


def expert_runs(state: dict) -> list:
    """The run records for experts in this pack, newest last.

    Filtered to grit-* because the table is about the experts. A session that
    also used `agent-browser` and `seo` spent real money there and the token
    report already says so; counting them here would answer a question nobody
    asked.
    """
    out = []
    for r in state.get("runs", []) or []:
        name = r.get("skill") or ""
        if name.startswith("grit-"):
            out.append(r)
    return out


def pct(n: int, d: int) -> str:
    if not d:
        return "n/a"
    return "%d%%" % round(100.0 * n / d)


def fraction(n: int, d: int) -> str:
    """Both counts, always. A percentage with no denominator beside it invites
    a comparison between a 3-run project and a 60-run one."""
    return "%d/%d" % (n, d) if d else "0/0"


# ------------------------------------------------------------------- the report
def report(project: str, rows: list, state: dict) -> str:
    runs = expert_runs(state)
    lines = []
    w = lines.append

    # abspath first: a project given as "." normalises to "." and the report
    # would be headed with a dot.
    name = os.path.basename(os.path.abspath(project)) or project
    w("## %s" % name)
    w("")

    if not rows and not runs:
        w("  No run log and no expert runs in the transcripts. There is nothing")
        w("  to report on, and deriving an assessment from the git log would be")
        w("  a guess dressed as a measurement.")
        return "\n".join(lines)

    # ---------------------------------------------------------- what was read
    unparsed = [r for r in rows if not r["parsed"]]
    good = [r for r in rows if r["parsed"]]
    w("  Read   %s log rows, %s expert runs in the transcripts" % (
        len(good), len(runs)))
    if unparsed:
        w("         %d log rows could not be parsed and are in no figure below" %
          len(unparsed))
    if not runs and good:
        w("         (no transcripts for this project: the observed figures are")
        w("          absent, not zero. Run grit-tokens here first.)")
    w("")

    # ------------------------------------------------------- 1. how runs ended
    #
    # The denominator rule, which is the whole reason for five outcomes:
    # blocked and inconclusive are reported and never counted as delivered,
    # and they never shrink the denominator either. A run that could not be
    # verified is not evidence that the expert works, and not evidence that it
    # does not.
    if good:
        tally = Counter(r["result"] for r in good)
        w("  How the runs ended")
        for k in ORDER:
            if tally.get(k):
                w("    %-14s %d" % (k, tally[k]))
        delivered = tally.get(PASSED, 0)
        w("    delivered      %s" % fraction(delivered, len(good)))
        if tally.get(UNKNOWN):
            w("    %d outcome cells did not parse. They are UNKNOWN, not passed:" %
              tally[UNKNOWN])
            for r in good:
                if r["result"] == UNKNOWN:
                    w("      %s: %r" % (r["expert"], r["outcome"][:60]))
        w("")

        # --------------------------------------------------- 2. route accuracy
        handed = tally.get(HANDED_BACK, 0)
        w("  Route accuracy   %s placed correctly" %
          fraction(len(good) - handed, len(good)))
        if handed and handed * 10 >= len(good):
            w("    Above one in ten. The fix is usually a clearer rule in")
            w("    grit-build's routing table, not a smarter router.")
        w("")

    # ------------------------------------------- 3. verification, from evidence
    changed = [r for r in runs if r.get("edits", 0) > 0]
    verified = [r for r in changed if r.get("checks")]
    if changed:
        w("  Verification (observed in the transcripts)")
        w("    %s runs that changed a file ran a check" %
          fraction(len(verified), len(changed)))
        silent = [r for r in changed if not r.get("checks")]
        for r in silent:
            w("      %s changed %d file(s) and ran nothing" %
              (r["skill"], r.get("edits", 0)))
        if not silent:
            w("      every run that changed code ran at least one check")
        w("")

    # The cross-check. This is the line to read first.
    if good and runs:
        claimed = [r for r in good if r.get("claims_check")]
        w("  Claimed against observed")
        w("    %d log rows claim a verification command" % len(claimed))
        w("    %d transcript runs actually ran one" % len(verified))
        if len(claimed) > len(verified) and runs:
            w("    More claims than observed runs. Some of that is the")
            w("    attribution below rather than a false claim, so go and look")
            w("    at the rows before concluding anything.")
        w("")

    # --------------------------------------------------------- 4. question load
    if runs:
        asked = sum(r.get("asked", 0) for r in runs)
        w("  Questions        %.1f per expert run (%d over %d runs)" %
          (asked / len(runs), asked, len(runs)))
        if asked == 0:
            w("    Zero is not automatically good. An expert that stops asking")
            w("    has started guessing.")
        w("")
    elif good:
        asked = sum(int(r["asked"]) for r in good if r["asked"].isdigit())
        w("  Questions        %d, self-reported" % asked)
        w("")

    # ------------------------------------------------------------- 5. friction
    if good:
        per_phase = defaultdict(int)
        for r in good:
            if r["filed"].isdigit():
                per_phase[r["phase"]] += int(r["filed"])
        total = sum(per_phase.values())
        if total:
            w("  Framework friction   %d Grit issues filed" % total)
            for phase in sorted(per_phase):
                if per_phase[phase]:
                    w("    phase %-4s %d" % (phase, per_phase[phase]))
            w("    This number says something about Grit, not about the experts.")
            w("")

    # --------------------------------------------------------------- 6. rework
    #
    # From the transcripts, because the log records a count of files and not
    # their names. A file three experts touched in one phase is usually
    # legitimate; the same expert changing it twice with a different decision
    # each time is a decision made without the information to make it.
    if runs:
        touched = defaultdict(set)
        for r in runs:
            for f in r.get("files", []) or []:
                touched[f].add(r["skill"])
        shared = sorted(((len(v), f, sorted(v)) for f, v in touched.items()
                         if len(v) >= 3), reverse=True)
        if shared:
            w("  Rework           %d file(s) touched by three or more experts" %
              len(shared))
            for count, path, who in shared[:5]:
                w("    %s  (%s)" % (os.path.basename(path), ", ".join(who)))
            w("")

    # ----------------------------------------------------------------- 7. cost
    if runs:
        spent = sum(r.get("cost", 0.0) for r in runs)
        if spent:
            w("  Cost             %.2f USD at list price across %d expert runs" %
              (spent, len(runs)))
            w("    List price is not a bill on a subscription plan. Say so when")
            w("    quoting it.")
            w("")

    # ---------------------------------------------------- what this cannot say
    stretched = [r for r in runs if r.get("attribution") == "until-next-request"]
    if stretched:
        w("  What the observed figures cannot claim")
        w("    A skill's instructions load into the agent already running, so")
        w("    there is no end boundary: a run record holds everything done")
        w("    from the invocation until the next request. With a router")
        w("    driving experts in sequence that is the expert's work. In a")
        w("    session where somebody invoked one expert and then kept going,")
        w("    it is not. %d of %d records are attributed this way." %
          (len(stretched), len(runs)))
        w("    A subagent gets no record at all: its work is in its own")
        w("    transcript, so it is in the cost figures and not in this table.")

    return "\n".join(lines)


# ------------------------------------------------------------------------ main
def projects_under(root: str) -> list:
    """Every directory under root that has a .grit folder."""
    found = []
    try:
        for entry in sorted(os.listdir(root)):
            path = os.path.join(root, entry)
            if os.path.isdir(os.path.join(path, ".grit")):
                found.append(path)
    except OSError as exc:
        print("could not list %s: %s" % (root, exc), file=sys.stderr)
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=".",
                    help="the project to report on (default: the current directory)")
    ap.add_argument("--portfolio",
                    help="report on every project with a .grit folder under this directory")
    ap.add_argument("--state",
                    help="the grit-tokens state file (default: <project>/.grit/token-usage.json)")
    args = ap.parse_args()

    targets = projects_under(args.portfolio) if args.portfolio else [args.project]
    if not targets:
        print("no project with a .grit folder found")
        return 1

    out = []
    for project in targets:
        log = os.path.join(project, ".grit", "run-log.md")
        state_path = args.state or os.path.join(project, ".grit", "token-usage.json")
        out.append(report(project, read_log(log), read_state(state_path)))

    print("# Expert report\n")
    print("\n\n".join(out))

    if len(targets) > 1:
        # The portfolio line that the per-project reports cannot show: which
        # projects are instrumented at all. Five of six here had a manifest and
        # nothing else, which is why this report had one project's data to work
        # from and not six.
        logged = [p for p in targets
                  if os.path.exists(os.path.join(p, ".grit", "run-log.md"))]
        print("\n\n## Across %d projects\n" % len(targets))
        print("  %s have a run log at all." % fraction(len(logged), len(targets)))
        if len(logged) < len(targets):
            print("  Without one there is no record of what happened in the rest,")
            print("  and no report can be written about them later.")
            for p in targets:
                if p not in logged:
                    print("    %s" % os.path.basename(os.path.normpath(p)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
