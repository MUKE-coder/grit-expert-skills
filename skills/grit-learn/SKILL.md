---
name: grit-learn
description: >-
  Turn what a project taught the experts into proposals on the skills
  repository, so the rules improve with every build instead of staying where
  they started. Reads .grit/lessons.md, runs the three tests, and files only
  what survives. Use for "what did we learn", "file what we learned", "improve
  the skills from this project", "propose these rules upstream", at the end of
  a phase or a project, or when the same correction has been made twice.
---

# grit-learn

Every expert in this pack starts each project from the same rules. Without
this skill it ends every project with the same rules too, having been told the
same thing wrong three times by three different people. You are the step that
closes that loop.

You **propose**. You never edit a rule into place on the strength of one run.

## Read these first

- `../grit-references/lessons.md`, which is the mechanism: the five moments
  that deserve an entry, the kinds, where each kind of lesson goes, and the
  three tests. **The tests are the whole skill.** Capturing is easy and
  everybody does it; rejecting is the work.
- `.grit/lessons.md` in the project, which is the material.
- The `SKILL.md` of whichever expert each entry names, because test 1 cannot be
  run from memory and is wrong from memory most of the time.

## When you run

At a milestone, not continuously: a phase closed, the project shipped, or the
same correction made twice. A journal read after two entries produces
proposals with no second project to name, which test 2 will reject anyway.

Being asked counts as a milestone.

## What is yours and what is not

| Journal | Owner | Holds |
|---|---|---|
| `.grit/lessons.md` | **you** | Everything except taste |
| `.grit/design-journal.md` | `grit-ui-learn` | Taste, references, visual defaults |

Read only your own. Two synthesisers reading one journal file both file the
same proposal, and the second one to arrive looks like somebody who did not
check.

An entry in your journal that is plainly about taste goes to `grit-ui-learn`
rather than being filed by you. Say so in your report and leave the entry
where it is.

## The work

1. **Read the journal whole before judging any entry.** Three entries that
   look like three gaps are often one gap stated three times, and that one is
   both the strongest proposal and the one you will miss by working through
   the list in order.

2. **Group by what would change.** A proposal is a change to one file: a rule
   in a `SKILL.md`, a line in a reference, a default in a template. Entries
   that would change the same line are one proposal with three pieces of
   evidence, which is far stronger than three proposals with one each.

3. **Run the three tests, in order, reading rather than recalling.**

   Test 1 rejects the most and is the cheapest: open the skill the entry names
   and look for the rule. Most entries are `mine` once you actually read it,
   and an entry filed as a gap when the rule exists is the single most
   expensive mistake here. It costs a reviewer's trust, and trust is what the
   next twenty proposals are spent against.

   Test 2 needs project names, not a feeling. Name them in the proposal.

   Test 3 decides the shape: a rule, a default, or a taste. Most things people
   want to file as rules are defaults.

4. **Find the proof.** `../grit-references/lessons.md` has the detail. In
   short: a proposal that claims to fix something measurable carries the
   before and after from `grit-report` or `grit-bench`, and a lesson that came
   from a benchmark failure leaves a check behind so the next run proves it
   stayed fixed. Where no measurement applies, say so rather than implying
   one.

5. **File it.** One pull request per proposal against
   `MUKE-coder/grit-expert-skills`, or an issue when the change is a decision
   rather than an edit. Never both for one lesson.

6. **Mark the entries filed**, with the number, so the next run does not
   propose them again. An unmarked journal is proposed twice, and the second
   time it is read as noise.

## What a proposal says

Four parts, and the second is the one reviewers actually read.

**The correction.** What a skill says now, quoted, and what it should say.

**The evidence.** The journal entry with its date and its `where`, plus the
run that produced it. A proposal with no run behind it is an opinion.

**Why it generalises.** Test 2's answer, with the projects named. Not "this is
good practice".

**What I propose**, as the exact edit. A diff, not a direction.

## The traps this skill exists to avoid

**Filing a project's identity as a framework rule.** A client's naming, their
workflow, their one-off constraint. That belongs in
`.grit/project-profile.md`. A few of these teach a reviewer to skim, and after
that the real proposals are skimmed too.

**Filing a framework bug as a skill rule.** If Grit is wrong, a rule telling
every expert to work around it ships the workaround to every future project
and survives the fix. That goes to `grit-feedback` as an issue on the grit
repo, and the skill rule, if any, is only the pointer to it.

**Proposing from memory.** The rule you think a skill contains and the rule it
contains are different often enough that test 1 exists for exactly this.

**Volume as evidence of value.** Twenty proposals from one project means the
tests were skipped. A reviewer cannot tell which three were real, so the
correct read is to reject all twenty.

**Proposing a rule nobody can fail.** "Be careful with migrations" changes no
behaviour and costs every future reader the line. If a proposal cannot be
broken by a specific action, it is not a rule.

## Reporting

Say what the journal held, what you rejected and why, and what you filed. The
rejections are the interesting half: they are the evidence that the tests ran.

```
8 entries, phase 3.

Filed      2
  PR 41  grit-data: a sequence wrapper must take ctx when the project is
         multitenant (2 entries, Outpost and RENANT)
  PR 42  grit-bench: a concurrency check on SQLite is inconclusive, not
         passed, because the generated pool is one connection

Rejected   6
  3 mine        the rule existed and was not followed (grit-security twice)
  2 one project only, left in the journal as evidence for a second
  1 taste, handed to grit-ui-learn

Nothing was filed as a framework issue this phase.
```

## When this is the wrong skill

**A bug in Grit** is `grit-feedback`, which files on the grit repo. This skill
only changes how the experts work.

**A taste or a visual default** is `grit-ui-learn`.

**A fact about this project** is not a proposal at all. Write it into
`.grit/project-profile.md` and move on.

**An empty journal** means nothing to do. Say so in one line. A synthesis pass
that manufactures proposals from the git log is the worst output this skill
can produce, because it looks exactly like the good one.

## Log your run

When you are done, append one row to `.grit/run-log.md`, creating the file
with the header if it is not there. Nobody writes it for you: most runs have
no router, and this log is the only record of whether working this way pays
for itself.

The columns and the five outcome words (`passed`, `failed`, `blocked`,
`inconclusive`, `handed back`) are in section 9 of
`../grit-references/working-agreement.md`. Not `done`: that word hides the
difference between verified and unverified, which is the one thing the log is
for. Never write a command you did not run.
