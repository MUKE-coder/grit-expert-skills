# The lessons loop

How a correction on a real project becomes a rule in this pack, and the tests
that stop the pack filling up with one client's preferences.

Every expert here starts each project from the same rules. Without this loop
it ends every project with the same rules too, having been told the same thing
wrong three times. The loop is cheap: six lines while the reason is fresh, and
a synthesis step somebody actually reviews.

`design-journal.md` is the UI family's version of this file and carries the
design-specific guidance. This one is for everybody.

---

## When to write an entry

Five moments. The first four are cheap to spot, because somebody is telling
you that you were wrong.

1. **You were overruled.** You did it one way, they changed it or asked for it
   changed.
2. **They stated a rule.** "Always do this." "Never that." "We do it this way
   here."
3. **You had to invent a rule** because nothing in any skill covered the case.
4. **The framework fought you**, and you worked around it. File the Grit issue
   first (`grit-feedback` owns that), then write the entry, with the issue
   number in it.
5. **A check you wrote caught something your own skill never mentions.** This
   is the most valuable kind and the least likely to be noticed, because
   nobody corrected you: the measurement did. A guard that fails for a reason
   the skill does not name is a gap in the skill.

**Write it when it happens, not at the end.** The reason is the most valuable
part of the entry and the first thing forgotten.

**Not while it is still being argued about.** A correction that gets corrected
again was never a learning.

---

## The entry

Six lines, in `.grit/lessons.md`. Keeping it this short is what makes it get
written at all.

```md
### 2026-12-18 The concurrency check that could not fail

- **expert:** grit-bench
- **did:** wrote a check for five concurrent orders against a stock of three
- **wanted:** the check to say it proves nothing on SQLite, where the
  generated app caps its pool at one connection and the five requests queue
- **why:** "a pass that cannot fail is worse than no check, because it is
  reported as evidence"
- **kind:** gap
- **where:** scenario-orders/checks.py, and the pool line in
  internal/database/database.go:223
```

`kind` is one of:

| kind | What happened |
|---|---|
| `correction` | A skill told you to do X; they wanted Y |
| `gap` | No skill said anything; you had to decide |
| `behaviour` | A rule they stated outright |
| `framework` | Grit was wrong. Carries the issue number |
| `mine` | The skill was right and you did not follow it |

**`mine` entries are written and never filed upstream.** They are the most
useful entries for whoever reads the journal later and the least useful in the
pack, because the rule already exists and already says the right thing.
Writing them down is also the only honest way to keep the other counts
meaningful: a journal with no `mine` entries is a journal somebody is curating.

---

## Where a lesson goes

The common failure is sending a lesson to the wrong place, and both
directions are expensive. A project fact proposed upstream is noise that
teaches people to ignore the rest; a framework bug written into a skill is a
workaround every future project inherits.

| What it is | Where it goes | Who takes it |
|---|---|---|
| A bug or gap in Grit | an issue on the grit repo | `grit-feedback` |
| A gap or wrong default in a skill | a pull request on this pack | `grit-learn` |
| A fact about this project | `.grit/project-profile.md` | whoever learned it |
| A taste or visual direction | `DESIGN.md`, or the taste library | `grit-ui-learn` |
| The rule was right and ignored | nowhere. The journal only | nobody |

---

## The three tests

Run all three before proposing anything. In this order, because the first is
the cheapest and rejects the most.

**1. Which of three things is it?** A correction of a default, a gap nothing
covered, or a rule that was already right and was not followed. The third
files nothing. Most entries are the third once you actually open the skill and
read it, which is why this test is first and why it must be done by reading
rather than by memory.

**2. Name the other projects.** Would this have been right on the last three
projects, named? Not "would it generalise" in the abstract: name them. If the
only evidence is one client saying one thing once, it is their preference until
it happens again. Leave the entry in the journal; a second project producing
the same correction is the moment it becomes a proposal, and the first
project's entry is the evidence.

  One exception, easy to claim wrongly: **a correction in Grit's own templates
  passes by construction**, because the scaffold is not a project, it is every
  project. Name the template file as the evidence. This does not extend to a
  correction made inside one generated project after generation.

**3. Invert it.** Never right inverted is a **rule**. Sometimes right inverted
is a **default**, so it is written as one and can be overridden. Often right
inverted is a **taste**, and it belongs in a library of options rather than in
an instruction.

---

## The proof, for anything that claims to improve something

A rule added because it felt right is a preference with a commit behind it.
The pack has two measurements now, and a proposal that claims to fix something
measurable should carry the before and after:

- `grit-report` for how the experts worked: a verification rate, a question
  load, a route accuracy.
- `grit-bench` for what they built: a check that failed before the rule and
  passes after it.

**A lesson that came from a benchmark failure should leave a check behind**,
so the next run proves it stayed fixed rather than proving nothing. That is the
whole loop: the bench finds it, the journal records it, `grit-learn` proposes
the rule, and the check is the regression test.

Where no measurement applies, say so in the proposal rather than implying one.

---

## What the loop may not do

**A skill never edits itself.** It proposes, and a person reads the proposal.
An agent rewriting its own instructions on the strength of one run is how a
pack of careful rules becomes a pile of overfitted ones, and the failure is
invisible because the thing that would catch it is the instruction that got
rewritten.

**A proposal is one change with one piece of evidence.** Five rules in one pull
request get accepted or rejected together, which means the weakest one decides.

**Most runs teach nothing, and saying so is the correct output.** A few
accepted proposals from a full project is the right outcome. Twenty means the
tests were skipped, and the next reader is right to ignore all of them.
