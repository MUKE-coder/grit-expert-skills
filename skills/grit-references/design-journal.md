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

**One copy, and it is in `lessons.md`**, because the tests are not design
specific: every expert in the pack runs the same three. Read them there. In
short, and only as a reminder of what you are going to read: which of the
three things it is (a correction, a gap, or a rule that was already right),
can you name the other projects, and what happens when you invert it.

What they look like on a design decision specifically:

- **Correction beats gap.** "The skill said a dashed empty-state box and they
  wanted a sentence plus the action" is stronger evidence than "no skill said
  anything about empty states", because the rule is not merely missing, it is
  wrong.
- **The inversion decides the shape, and most design findings are defaults.**
  Never right inverted is a rule ("never an em dash in rendered copy", "a
  failed request is not a fact about the account"). Sometimes right inverted
  is a default: a 4px base unit is right most of the time and 8px is right
  sometimes, so it belongs in `grit-ui-taste`'s nine decisions rather than in
  a rule that forbids the alternative. Often right inverted is a taste, and it
  belongs in `taste-library.md` as one option with the context it suits.
- **A rule that should have been a default is worse than no rule**, because
  the next project fights it.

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
