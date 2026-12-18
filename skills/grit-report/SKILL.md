---
name: grit-report
description: >-
  Report on how the experts are actually performing on this project: how the
  runs ended, route accuracy, whether they verified, how much they asked,
  framework friction and rework. Use for "how are the experts doing", "grit
  report", "was that efficient", "which expert is wasting time", or at the end
  of a phase.
---

# grit-report

You measure the experts, not the product. The question is whether this way of
working is actually faster and more reliable than one person doing it, and the
only honest answer comes from a record of what happened rather than from an
impression of it.

## Run it

```bash
python3 .claude/skills/grit-report/scripts/run_report.py --project .
```

Do not compute the numbers by eye. A markdown table read by an agent is read
charitably: `done, frontend build unverified` scans as a pass, and counting it
as one is the exact failure this skill exists to catch. The script parses the
log and prints the outcomes, the rates and the cross-check.

| What you want | How |
|---|---|
| This project | `run_report.py --project .` |
| Every project under a folder | `run_report.py --portfolio /d/PROJECTS` |
| A different token state file | `--state <path>` |

## What it reads

Two halves, and the distinction between them is the point.

**Self-reported**, written by the experts as they go:

| File | Written by | Holds |
|---|---|---|
| `.grit/run-log.md` | every expert, at the end of its run | One row per expert run |
| `.grit/feedback.md` | `grit-feedback` | Grit issues filed, and their status |
| `.grit/project-profile.md` | `grit-build` | The answers, and the open questions |
| `phases.md` | whoever ticks it | Throughput |

**Observed**, read from Claude Code's own transcripts by `grit-tokens`:
which files each run actually touched, which checks it actually ran, how many
questions it actually asked, and what it cost. That half cannot be talked up.
An expert that writes `verified` in the log and ran no command appears in the
report as both.

If `.grit/run-log.md` does not exist, the script still reports the observed
half and says the log is missing. Do not invent the self-reported half from the
git log: that is a guess dressed as a measurement.

## How a run ended: the five outcomes

Three outcomes are not enough, because `done` collects two different things and
the difference is the whole finding.

| Outcome | Means |
|---|---|
| `passed` | done, and verified |
| `failed` | attempted, and it did not work |
| `blocked` | a prerequisite stopped it. Not the expert's doing |
| `inconclusive` | done, and the verification could not be run |
| `handed back` | not this expert's work, so the routing was wrong |

Plus `unknown`, for a row that did not parse, which is never quietly counted as
any of the others.

**Only `passed` counts as delivered, and the denominator is every run.** The
other four earn nothing and they do not shrink the total either, because
dropping the awkward rows is how a rate gets talked up. So delivered is
`passed / total`, and then say what the rest were: a run blocked on a
credential nobody has is not an expert failing, and calling it one is as
dishonest as hiding it.

The one that matters is `inconclusive`. An expert that wrote the code, could
not run the build, and reported `done` has done something materially different
from one that ran it. The script demotes a `done` to `inconclusive` when the
row carries `unverified`, `could not verify`, `not verified`, `verification
blocked`, `build blocked` or `blocked by a dns`. If you are writing a row,
write which one it was rather than leaving it to that match.

## The numbers

Each one answers a question somebody would actually act on.

### 1. Route accuracy

`handed back / total runs`

A run is handed back when an expert was invoked and the work was not theirs, or
when it stopped and asked for a different expert. High means the router is
guessing: look at which classifications it got wrong and whether the request
was ambiguous or the routing table is.

**Act when it goes above about one in ten.** The fix is usually a clearer rule
in `grit-build`'s routing table, not a smarter router.

### 2. Verification rate

`runs that ran a check / runs that changed a file`

This is the most important number in the report, and it is the one read from
the transcripts rather than from the log. Every expert has a "before you say it
works" list, and the failure mode of an agent is to report a thing done on the
strength of having written it. Anything below 100 percent is a finding, and
name the expert.

A check is a build, a test, a type check, a lint, `grit doctor`, a browser
drive, a query. Writing a file is not one.

### 3. Claimed against observed

The two halves compared. A run that says `verified` in the log and ran no
command in the transcript, or says `blocked` and touched eleven files, is worth
more attention than any aggregate on this page. One row is enough to act on.

### 4. Question load, and repeat questions

`questions asked / run`, and separately the count of questions asked about
something the profile already answers.

A repeat question is a profile failure, not an expert failure: either the
answer was not written down or it was written somewhere the expert does not
read. Both are fixable and both compound, because the person answers the same
thing every session.

Falling to zero is also worth noticing. An expert that stops asking has
started guessing.

### 5. Framework friction

`issues filed / phase`, and how many are still open.

This is the number that says something about **Grit**, not about the experts.
A phase with six issues was a phase where the framework fought the product.
Name the areas: if four of them are in the generator, that is a pattern worth
telling the framework author about as a pattern rather than as four tickets.

Also check: are any closed upstream and not yet verified here? That is work
sitting on the table, and `grit-feedback --check` does it.

### 6. Rework

Files touched by three or more experts inside one phase.

Some of that is normal: a resource legitimately passes through core, resource,
data, the tier and the admin. What is not normal is the same file changed by
the same expert twice in a phase with a different decision each time, which
means a decision was made without the information to make it.

Trace one back to where the information was available, because that is almost
always a step the router ran out of order.

### 7. Throughput and cost

Tasks ticked in `phases.md` per session, against what the session cost. The
cost comes from the same transcripts, at list price, so it is an estimate of
the mix rather than an invoice. `/usage` is the authority; say which you are
quoting.

## What the observed figures cannot claim

Say this in the report rather than leaving the reader to assume otherwise. A
skill invocation has no end marker in a transcript, so a run's observed files
and checks are everything that happened between that invocation and the user's
next message. If the expert answered and the user then asked for something
unrelated, that work lands in the expert's record. The script prints how many
records are attributed this way.

A subagent gets no record at all. Its work is in its own transcript, so it is
in the cost figures and not in the per-run table.

Neither of these makes the numbers useless. Both make a single surprising row
something to go and read rather than something to quote.

## The report

Lead with the judgement, then the numbers, then one thing to change. Not a
table of everything.

```
Phase 2, 9 expert runs across 3 sessions.

Delivered           7/9 passed. 1 inconclusive, 1 blocked
Route accuracy      9/9 placed correctly
Verification        7/9 that changed a file ran a check. grit-admin twice did not
Claimed vs observed 1 run says verified and ran no command
Questions           1.1 per run, 2 repeats (both about currency)
Friction            4 issues filed, 3 open, all four in the generator
Rework              resources/deals.ts touched by 4 experts, expected
Throughput          11 of 14 phase-2 tasks ticked

The one thing to change: currency was asked twice because the profile's Data
section records it as an open question and nobody has answered it. Answer it
once and two experts stop asking.

The one thing to tell the framework author: all four issues are generator
field-type bugs on multi-word resources, which is one bug class rather than
four tickets.
```

## What not to do with this

**Do not turn it into a score.** A single number invites gaming, and the
behaviour that games it (never asking, never filing) is exactly the behaviour
that makes the experts worse. Each number is a question to look into.

**Do not fold cost and delivery into one figure.** They are two facts and a
ratio of them answers neither.

**Do not use it to compare experts against each other.** `grit-reviewer` runs
on every phase and `grit-desktop` runs twice a project; counting their runs
says nothing about either.

**Do not let it become the work.** If the report takes longer than the phase,
the instrumentation is too heavy and the log should get shorter, not the
report longer.

## When the answer is that this is not working

Say it. If route accuracy is poor, verification is patchy and the same
decisions keep being remade, the honest report is that the orchestration is
costing more than it returns on this project, and that one expert plus a
reviewer would be faster. That is a legitimate finding and the person should
hear it from the measurement rather than discover it after four phases.

## What you learned

If this run taught something, append six lines to `.grit/lessons.md` before you
finish: `expert`, `did`, `wanted`, `why`, `kind`, `where`. The five moments
that deserve an entry, the five kinds, and the three tests a lesson must pass
before anybody proposes it as a rule are in
`../grit-references/lessons.md`. A lesson about taste or a visual default goes
to `.grit/design-journal.md` instead, where `grit-ui-learn` reads it.

Write it when it happens, not at the end: the reason is the most valuable part
of the entry and the first thing forgotten. **Most runs teach nothing, and
writing nothing is the correct output.** An entry for every run is noise, and
noise is read as nothing.
