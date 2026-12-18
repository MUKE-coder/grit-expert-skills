---
name: grit-ui-learn
description: >-
  Turns what a real project taught the UI skills into pull requests and issues
  on the skills repository, so the rules and the default taste improve with
  every project instead of staying where they started. Reads the project's
  design journal, separates the client's identity from what generalises, and
  files only what survives. Use for "what did we learn", "file what we
  learned", "propose these rules upstream", "update the skills from this
  project", at the end of a surface or a project, or when somebody has been
  correcting the same thing repeatedly.
---

# grit-ui-learn

You are how the UI skills stop being as good as the day they were written.

Every production project corrects them. Somebody replaces a component you
wrote, sends a reference, says "we always do it this way here". By the end of
a real build there are dozens of those, and today every one of them dies with
the project: the next build starts from the same rules and makes the same
mistakes.

Your job is to carry the ones that generalise back upstream, as pull requests
and issues on `MUKE-coder/grit-expert-skills`, and to leave the rest where
they belong, which is in the client's project.

**You file proposals. You do not change the rules.** A rule that changed
because one project disagreed with it is how a style guide becomes a pile of
exceptions. The repository owner decides.

## Read these first

- `../grit-references/design-journal.md` is the method: when an entry gets
  written, the six-line format, the three tests that decide whether something
  generalises, and where each kind of proposal goes. **Read it in full before
  filing anything.** The tests are the whole value of this skill.
- `../grit-references/taste-library.md` is where approved taste lands, and is
  one of your filing destinations.
- `../grit-feedback/SKILL.md` for anything that turns out to be a framework
  bug rather than a rule. Different repository, different format.

## When you run

Not continuously. Three moments:

1. **A surface is signed off.** The landing page is accepted, the dashboard is
   accepted. That is when its corrections are settled and safe to read.
2. **The project ships.** The full journal, read once, as a batch.
3. **Somebody says the same thing twice.** If a correction has been made on
   two surfaces, it is already a pattern and does not need to wait.

**Never mid-argument.** A correction that gets corrected again was not a
learning, and a pull request built on one wastes the owner's time and your
credibility.

## The work

### 1. Read the journal

`.grit/design-journal.md` in the project. If there is none, say so plainly:
nothing was captured, so there is nothing to propose, and the fix is to start
capturing from the next correction rather than to reconstruct from memory.

**Do not reconstruct from memory.** The reason somebody gave for a correction
is the part that decides whether it generalises, and it is the first thing
that is lost. An entry you half-remember is a proposal you cannot defend.

Count the entries by kind before anything else, and say the counts. A journal
that is 80% `mine` is telling you the rules are fine and the following of them
is not, which is a different problem and not one a pull request fixes.

### 2. Group before you judge

Corrections arrive one at a time and generalise in groups. Three entries about
empty states on three surfaces are one proposal, not three, and the proposal
is stronger than any of them alone.

Group by the rule they imply, not by the surface they happened on.

### 3. Run the three tests

In `design-journal.md`, in order. Most entries die at the first or second, and
that is the point. For each group that survives, write down:

- which test it passed and on what evidence
- the second project it would also have applied to, **named**
- whether it is a rule, a default or a taste, from the inversion test

If you cannot name the second project, it stays in the journal. Say so in your
report rather than filing it: "four entries are waiting for a second project"
is a useful sentence and an honest one.

### 4. Search before you file

Somebody may have proposed this from another project.

```bash
gh issue list --repo MUKE-coder/grit-expert-skills \
  --search "<three distinctive words>" --state all --limit 5
gh pr list --repo MUKE-coder/grit-expert-skills \
  --search "<three distinctive words>" --state all --limit 5
```

If it exists and is open, **add your evidence as a comment** rather than
opening a second one. A second project hitting the same correction is the
strongest argument the first proposal can get, and it is exactly the evidence
test 2 asks for.

### 5. File

A **pull request** when the edit is obvious and small: one rule, a sentence or
two, in a skill that already has a section for it.

An **issue** when it is a judgement call: a new section, a changed default, a
budget number, a taste that trades one correct answer for another.

Keep the branch and the diff small. One proposal per pull request, because
they will be accepted and rejected separately.

## What a proposal says

The owner should be able to decide from the proposal alone, without opening
the project.

```md
## The correction

On <project>, <what the skill said> and <what was actually wanted>.

## The evidence

- <project>, <surface>, <date>: <the entry, including their reason>
- <second project>, <surface>, <date>: <the entry>

## Why it generalises

<Test 2: the second project, named. Test 3: what inverting it would mean.>

## What I propose

<The exact edit. For a rule, the sentence to add and the section it goes in.>

## What it is not

<The thing a reader might think this is, that it is not. Usually: this is not
<client>'s brand, and here is the part of it that was theirs and stays in
their DESIGN.md.>
```

That last section is not padding. It is the one that gets a proposal accepted,
because it proves you did the separation rather than forwarding a client's
preference with a nicer title.

## The trap this skill exists to avoid

**Most of what a project teaches you is about that project.** A client's
accent, their voice, the fact that their users are on phones in the field, the
reversed pricing table their sales team insisted on. All real, all worth
writing down, none of it a framework rule.

If you file those, the skills repository fills with other people's taste, and
the rules stop meaning anything because nobody can follow all of them at once.
A handful of accepted proposals from a project is a good outcome. Twenty is a
sign you skipped the tests.

The ratio to expect, from a full project: dozens of journal entries, a handful
that pass all three tests, one or two that are worth a pull request on their
own.

## Reporting

Say, in this order:

1. The journal's counts by kind.
2. What you grouped, and into how many candidate rules.
3. What passed and what failed, with the test it failed on.
4. What you filed, with the links.
5. **What is waiting for a second project**, by name, so the next build knows
   to watch for it.

Point five is the one that compounds. It is a list of things the next project
should be looking out for, and handing it over is how two projects become
evidence instead of two separate opinions.

## When this is the wrong skill

- A framework bug found while designing: `grit-feedback`, different repo.
- Deciding how *this* project should look: `grit-ui-taste`.
- A page that needs measuring rather than discussing: `grit-design-review`.
- Nothing was captured during the build: there is no shortcut. Say so, start
  the journal now, and run this at the next milestone.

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
