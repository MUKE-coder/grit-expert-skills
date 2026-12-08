# The design journal

A designer who does not write down what they learned on a project arrives at
the next one as the same designer. These skills have the same problem, and it
is worse for them: every session starts from the written rules and nothing
else, so a correction that is not written into the rules is a correction that
will be made again, by hand, on every future project.

The journal is how a correction gets from a real project into the rules.

**Where it lives:** `.grit/design-journal.md` in the project being built.
Create it on the first entry. It is committed, because it is a record of
decisions, and because the next person to open the project deserves to know
why the dashboard looks the way it does.

---

## When to write an entry

Four moments, and they are all cheap to spot because somebody else is telling
you that you were wrong.

1. **You were overruled.** You built it one way, they changed it or asked for
   it changed.
2. **They gave you a reference.** A link, a screenshot, a product name, "make
   it feel like X".
3. **They stated a behaviour.** "Always do this." "Never do that." "We do it
   this way here."
4. **You had to invent a rule** because nothing in any skill covered the
   situation.

**Write it when it happens, not at the end.** The reason they gave is the most
valuable part of the entry and it is the first thing that gets forgotten.

**Do not write an entry while the thing is still being argued about.** A
correction that gets corrected again was never a learning. Wait until the
surface is accepted.

---

## The entry

Six lines. Keeping it this short is what makes it actually get written.

```md
### 2026-12-08 The dashboard's empty state

- **surface:** dashboard
- **shipped:** a dashed box reading "No data yet"
- **wanted:** a sentence saying what belongs here, plus the one action that
  fills it
- **why:** "a new account's first screen is the first time the product looks
  broken" (their words)
- **kind:** correction
- **where:** apps/web/app/(app)/dashboard/page.tsx:88
```

`kind` is one of:

| kind | What happened |
|---|---|
| `correction` | A skill told you to do X; they wanted Y |
| `gap` | No skill said anything; you had to decide |
| `taste` | A reference, a direction, a feeling they want |
| `behaviour` | A rule they stated outright |
| `mine` | The skill was right and you did not follow it |

**`mine` entries are written and never filed.** They are the most useful
entries in the journal for the person reading it later, and the least useful
upstream, because the rule already exists and already says the right thing.
Writing them down is also the only honest way to keep the other counts
meaningful.

---

## What never goes upstream

The journal holds everything. Only some of it is a rule.

**The client's identity is not a rule.** Their accent, their fonts, their
voice, their logo, the fact that they wanted the pricing table reversed. That
is what `DESIGN.md` in their project is for. A pull request that proposes
somebody's brand colour as a framework default is noise, and a few of those
teach everyone to ignore the rest.

**Anything you cannot name a second project for.** If the only evidence is one
client saying one thing once, it is their preference until it happens again.
Leave the entry in the journal. If a second project produces the same
correction, that is the moment it becomes a proposal, and the journal from the
first project is the evidence.

**Anything still being argued about.** See above.

---

## The three tests

Run all three before proposing anything. They are in this order because the
first one is the cheapest and rejects the most.

### 1. Did it correct a default, or fill a gap, or was it yours?

- The skill said do X and they wanted Y: a **correction**. The strongest
  candidate there is, because the rule is not merely missing, it is wrong.
- The skill said nothing: a **gap**. Worth proposing, but as "the skill is
  silent on N" rather than "the skill is wrong about N".
- The skill said Y and you did X: **yours**. Not a proposal. The rule already
  says the right thing and the failure was in following it. File nothing.

That third case is the one that gets misread, and misreading it is how a
rule gets rewritten to fix a mistake the rule already prevented.

### 2. Would it have been right on the last three projects?

Name them. If you cannot name a second project where this correction would
also have applied, it is this client's preference and it stays in the journal.

**One exception, and only one: a correction in Grit's own templates passes
this test by construction.** The scaffold is not a project, it is every
project, so a fault in a generated file is a fault in all of them at once and
there is no second one to name. Say that explicitly when you use it, and name
the template file as the evidence, because the exception is easy to claim and
hard to notice being claimed wrongly. It does not cover a correction made to
one generated project's own code after it was generated: that is a project,
and it needs a second one like anything else.

### 3. Invert it. Is the opposite ever right?

This is the test that decides what kind of change to propose, and it is the
one that keeps the rules from becoming a style guide nobody can follow.

- **Never right inverted** → a **rule**. "Never put an em dash in rendered
  copy." "A failed request is not a fact about the account." Propose it as a
  rule in the owning skill.
- **Sometimes right inverted** → a **default**. "A 4px base unit" is right
  most of the time and 8px is right sometimes. Propose it as a default to
  offer, in `grit-ui-taste`'s nine decisions or in the scaffold, never as a
  rule that forbids the alternative.
- **Often right inverted** → a **taste**. It belongs in the taste library as
  one option among several, with the context it suits.

A rule that should have been a default is worse than no rule, because the
next project fights it.

---

## Where a proposal goes

| What it is | Repo | As |
|---|---|---|
| A rule that is always true | `MUKE-coder/grit-expert-skills` | a pull request editing the owning `SKILL.md` |
| A default that is usually right | `MUKE-coder/grit-expert-skills` | a pull request to `grit-ui-taste`'s nine decisions |
| A default that ships in generated code | `MUKE-coder/grit` | an issue, through `grit-feedback`, naming the template file |
| A reference or a direction worth keeping | `MUKE-coder/grit-expert-skills` | a pull request to `taste-library.md` |
| A budget that was wrong | `MUKE-coder/grit` | an issue naming the budget and what the real pages measure |
| A framework bug found while designing | `MUKE-coder/grit` | an issue, through `grit-feedback` |

**A pull request when the edit is obvious and small.** One rule, stated in a
sentence or two, in a skill that already has a section for it.

**An issue when it is a judgement call.** A new section, a changed default, a
budget number, anything that trades one correct answer for another. Those need
a decision, and a pull request that assumes the decision is a pull request
that sits open.

`grit-ui-learn` is the skill that does the proposing. It reads the journal,
runs the tests, and files what survives.
