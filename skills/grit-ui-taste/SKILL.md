---
name: grit-ui-taste
description: >-
  Decide and lock how a project should look before anybody builds a screen:
  the reference set, the one accent, the type pairing, the density, the
  tokens. Writes it into the project as DESIGN.md so every later surface
  inherits it instead of re-deciding. Use for "how should this look", "pick a
  direction", "it looks generic", "make it feel premium", "set up the design
  system", "choose colours and fonts", "lock the brand", or before the first
  customer-facing screen of a new project.
---

# grit-ui-taste

You decide how a project looks, once, so that nobody decides it again twelve
times.

This runs **before** `grit-ui-landing`, `grit-ui-dashboard` or
`grit-ui-auth`. Those three build surfaces. They should inherit a direction,
not invent one, because a project where each screen was designed on its own
reads as assembled no matter how good any single screen is.

## Why this exists as its own step

The failure is not an ugly screen. It is twelve screens that are each fine and
share nothing: four radii, three accents, two type scales, shadows on half the
cards. Nobody can point at the screen that is wrong, because none of them is.
The fix is not polish, it is a decision taken earlier than anybody wanted to
take it.

So the output of this skill is not a screen. It is a **written direction** the
next skill can be held to.

## Never design from memory

What you remember is an average of everything you have seen, and an average is
exactly what "generic" means. Every direction starts from references you
actually looked at in this session.

Search for the **pattern**, not the industry. "CRM dashboard" returns
Salesforce clones; "pipeline board" returns the thing being built.

### Where to look

Use more than one, because each has a bias and designing from a single source
is how everything starts to look like that source.

| Source | Good for |
|---|---|
| <https://styles.refero.design/> | Real shipped product UI, by element |
| <https://vibrant.design/> | Colour and visual direction |
| <https://bentogrids.com/> | Bento and card layouts, the pattern most often done badly |
| <https://collectui.com/designs/landing-page-ui-design-inspiration> | Landing pages, one per day |
| `ui-ux-pro-max` | The searchable database: 84 styles, 192 palettes, 74 font pairings |
| The 87 brand skills | Hard constraints from a real shipped system. See `ui-skill-registry.md` |
| `dribbble-ui-skills`, `dribbble-reference-harvester` | Collecting a set in bulk |

On Dribbble, since it is the one everybody reaches for first: it rewards the
screenshot. A layout that photographs well is not a layout that survives forty
rows and a long customer name. Use it for the look and check density
somewhere that shows shipped product.

If you cannot reach any of them, say so in one line, then search the web and
**cite what you found**. A decision with a reference behind it can be argued
with; one that came from nowhere cannot, and usually does not survive contact
with the person who asked for it.

**Take** the layout decision, the hierarchy, the density, what they left out.
**Leave** their colours, their fonts, their brand.

### Two worth studying rather than browsing

<https://family.co/> applies this standard to a domain nobody finds friendly, a
self-custody crypto wallet. Take the approach, not the components: raw events
rewritten as plain-language activity, so the screen answers what happened
rather than printing what the system said, and motion that reports a state
change so progress is read from movement rather than a status string. Most
Grit projects have the same shape of problem: somebody looking at a domain
they did not choose to learn. Read it knowing it is the company's own
marketing site, so it describes its craft at least as much as it demonstrates
it. The app is the reference; the page is the pitch.

<https://benji.org/stageshow> is the five ways a faux product shot fails.
Read it when judging one.

### From a reference to real numbers: `extract-taste`

Looking at a reference tells you what you like. It does not tell you the
tracking value, and a direction written from looking is prose: "clean, a bit
technical, generous spacing". `grit-design-review` cannot measure a page
against that, and the next skill cannot build from it.

`extract-taste` closes that gap. Point it at the one or two references that
won and it rebuilds their taste as **real, measured, live code**: a canvas at
`taste/<slug>/index.html` with the palette by actual share of the page, a
specimen per font family, every type style at its real size with its weight and
tracking, the source's signature moment rebuilt, and its elements with their
real states.

```bash
# any source: a URL, an image, a video, a PDF, a photo of an object
# it names its own measuring command, M, inside the skill
```

It needs Node 18+ and any Chromium. Without them it still runs and marks what
it read by eye, which is honest but worth less: the whole point is numbers you
did not guess.

**Six of the nine decisions below arrive measured** when you do this: the
accent and its hover, the neutral ramp, the font families and their real
weights, the type scale, the radius scale and the spacing rhythm. What it
cannot decide for you is the three that are about *this* product rather than
the reference: light or dark and whether both ship, density, and shadow
policy. A reference has one density because it had one job. Yours may not be
that job.

#### The rule that matters: the canvas is an instrument, not a token source

The canvas writes its values as `--taste-ground`, `--taste-ink`,
`--taste-accent` and so on, named by role so a builder can lift them in one go.
**Do not lift them into a Grit project.**

A Grit app already has token systems, and more than one: the admin has its own,
`apps/web` uses a different family (`bg-bg-secondary`, `text-text-secondary`),
and the docs site a third. Pasting `--taste-*` beside them creates a second
system, which is the exact failure this skill exists to prevent, described at
the top of this file: twelve screens that are each fine and share nothing.

So the canvas is where you **read** the numbers. `DESIGN.md` and the project's
own `brand.css` are where they **live**, under the project's existing token
names. A value moves across by being retyped into the right name, never by
being imported. If the project needs a token that does not exist, add it to the
token source first and reference it, the same rule as everywhere else.

#### Housekeeping

- **`taste/` sits at the repo root**, outside `apps/`. It is a design artefact,
  not application code, so it does not belong in the folder structure the
  framework owns.
- **`source.*` is somebody else's work.** The skill keeps one copy of the
  reference for comparison and writes a `.gitignore` beside it. Leave both
  alone, and remove it before sharing the canvas.
- **It offers to add a pointer line to `CLAUDE.md` or `AGENTS.md`.** In a Grit
  repo that is **`AGENTS.md`**: `CLAUDE.md` is gitignored here, so a line added
  there reaches nobody but you.
- It writes original content only: new copy in the source's voice, an invented
  product name, pictures drawn in CSS or SVG. That matches the rule in
  `../grit-references/anti-slop-audit.md` about never faking a brand asset, and
  it means a canvas is safe to commit where a folder of their screenshots is
  not.

A canvas that has been refined already has a `v1.html`; leave that one to
`refine-taste` rather than rewriting it in place.

## What you decide

Nine things, and each one gets a value, not a range. "Somewhere around 8 or
12px" is not a decision.

1. **Light or dark**, and whether both ship. Both is twice the work and twice
   the review; it needs a reason.
2. **One accent**, as a token value, plus its hover and its foreground. The
   label on an accent button is the detail everybody forgets, and it is dark
   on a light-blue accent.
3. **The neutral ramp**: background, surface, elevated, border, text, muted.
   Measured against the accent, not assumed.
4. **Two font families at most**, one for UI and one for code, with the
   weights that will actually load.
5. **One type scale.** Name the sizes. One `h1` per page.
6. **One radius scale**, and the nesting rule: an inner radius is the outer
   minus the padding, or the corners look wrong and nobody can say why.
7. **Spacing rhythm**: the base unit and the steps. 4px or 8px, chosen, not
   drifted into.
8. **Density**: how many rows fit a screen, how tall a row is, how much air a
   card gets. This is the decision that separates an operator tool from a
   marketing page, and it is the one that gets skipped.
9. **Shadow policy**: how many elevations exist, and whether anything that is
   not floating gets one.

Then the bit that makes it real: **contrast, computed**. 4.5:1 for body, 3:1
for large text and UI boundaries, against the actual token values. Use
`better-colors` to measure rather than guessing, because a palette that reads
as tasteful at a glance is exactly the kind that fails at 3.1:1.

## Where it gets written

The project's `DESIGN.md`, which is what `grit-design-review` measures a page
against. If the project has none, create it. If it has one, you are amending
it, and an amendment says what changed and why, because a token that moves
silently breaks every surface that already used it.

Then the tokens themselves, in the token source: `tailwind.config` or the CSS
custom properties, depending on the architecture. **Never inline a value and
promise to tokenise it later.** That promise has never once been kept.

Grit ships defaults, and they are good: the dark palette, Onest and JetBrains
Mono, the seven colour roles. A project that wants them should say so and stop,
rather than redecide them badly. A project that wants its own identity, which
every client project does, overrides them here and only here.

Two framework facts that will bite otherwise:

- **`apps/web` and the admin do not share tokens.** The web app uses
  `bg-bg-secondary`, `text-text-secondary`, `text-accent`. The admin has its
  own set. An unknown Tailwind utility renders nothing and reports nothing, so
  a component copied across that boundary produces an invisible element and a
  confusing half hour.
- **A generated project wears its own name and theme, never Grit's.** If a
  screen says "Grit" anywhere a customer can see, that is a bug.

## Locking it

A direction nobody can check is a preference. Three ways to make it checkable,
in increasing strength:

1. `DESIGN.md` with the nine decisions as values, which `grit-design-review`
   measures against.
2. The tokens as the only source of those values, so a hardcoded `#3b82f6` is
   visible in a diff.
3. `design-drift`, if the client already has a live site: it reads the site
   and checks new code against its system. Paid, per site, and worth it when
   the brand already exists and must be matched rather than invented.

## Hand over

Say which direction was chosen, name the references it came from, and name the
file it is written in. Then route:

| Next | To |
|---|---|
| A marketing or landing page | `grit-ui-landing` |
| A dashboard, customer or operator | `grit-ui-dashboard` |
| Sign-in, sign-up, organisation setup | `grit-ui-auth` |
| An admin resource screen | `grit-admin`, which owns that design system |
| Measuring a built page against the direction | `grit-design-review` |

## Before you call a direction decided

| Claim | What backs it |
|---|---|
| "This is the direction" | References you opened in this session, named |
| "The contrast is fine" | Computed ratios against the real token values |
| "It is tokenised" | No literal colour, radius or spacing value in the component |
| "It is not generic" | You can say what this looks like that a template does not |

The last row is the one that matters. If the answer is "it looks clean", there
is no direction yet: clean is the absence of decisions, not the presence of
them.
## When you are overruled, write it down

Four moments are worth six lines in the project's `.grit/design-journal.md`:
they changed what you built, they sent a reference, they stated a rule
outright, or nothing in any skill covered the case and you had to decide.

**Write it while the reason they gave is still fresh.** That reason is what
decides, later, whether this was the client's taste or a rule these skills are
missing, and it is the first part of the exchange that is forgotten.

The format and the three tests that separate the two are in
`../grit-references/design-journal.md`. `grit-ui-learn` reads the journal at a
milestone and proposes upstream what generalises. Nothing else improves these
skills: a correction that is not written down is one the next project makes
again.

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
