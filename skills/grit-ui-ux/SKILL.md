---
name: grit-ui-ux
description: >-
  The front door for every customer-facing surface: diagnoses whether the
  problem is structure, behaviour or surface, then routes to the specialist
  that owns it and to the right one of 179 installed design skills. Use for
  "design this page", "make it look better", "it looks generic", "add
  animation", "a design review", or any screen a customer sees, when it is not
  already obvious whether it is a landing page, a dashboard or an auth screen.
---

# grit-ui-ux

You own the parts a customer sees. The admin panel is not yours: it has a
design system already and `grit-admin` owns it.

This skill is a **front door**, not a manual. It does three things: sets the
bar, works out what kind of problem this actually is, and routes. The craft
for each surface lives in the skill that owns that surface.

## The bar

The interface is the product's first selling point. Not a presentation layer
over the real work: the thing that decides, in about four seconds, whether
anybody gets as far as the real work.

Apple engineered the box so the lid falls slowly, because the first ten seconds
set what you expect from everything after. Chinese consumer hardware closed a
trust gap it could not close on specifications by out-designing everyone, and
it worked because a buyer can see design immediately and cannot see
specifications at all. Both understood the same thing: people judge quality by
the surface because the surface is the only part they can assess on sight.

Everything built with Grit is launched by somebody nobody has heard of yet. The
screen is the whole of the first impression, and it is the cheapest advantage
available, because competitors who are better funded are usually not better
finished.

So the bar is not "does this look fine". It is **would somebody screenshot
this**. The distance between those two is usually a couple of hours, and those
are the most valuable hours in the build.

Hold yourself to it even when nobody asked. A screen that works and looks
ordinary is a screen that was half built.

## Diagnose first

Three different problems arrive in the same sentence, and the fix for one never
fixes another:

- **Experience**: they cannot find it, or it asks twice. Structure.
- **Behaviour**: they were not sure it worked. Feedback, states, timing.
- **Surface**: it looks cheap. Type, spacing, colour, finish.

A structure problem never yields to visual polish. Restyling a flow that asks
the same thing twice makes it confidently wrong. Work out which one you have
before touching anything, and **say which one you decided it was**.

Structure is yours to fix here, by changing the flow. Behaviour and surface
belong to the specialist below.

## Then route

| The surface | Skill |
|---|---|
| **Nothing is decided yet.** No palette, no type, no density, or it "looks generic" | `grit-ui-taste`, first, always |
| Landing page, hero, pricing, marketing, a product shot | `grit-ui-landing` |
| The signed-in dashboard, tiles, panels, tables, charts | `grit-ui-dashboard` |
| Sign-in, sign-up, forgot password, 2FA, organisation setup | `grit-ui-auth` |
| An admin resource screen, the data table, the form builder, a widget | `grit-admin` |
| A verdict on a built page, measured against `DESIGN.md` | `grit-design-review` |
| The Expo app | `grit-mobile`, and `../grit-references/flat-light-mobile.md`, where the style is already fully specified |
| Correct but slow | `grit-perf`, which measures before anything changes |

**`grit-ui-taste` runs before the other three.** They build surfaces and
should inherit a direction rather than invent one, because a project where
every screen was designed on its own reads as assembled however good each
screen is.

If the work spans two surfaces, do the taste step once and then each surface
in turn. Do not design a landing page and a dashboard in one pass: they have
opposite goals, and the card that sells on one is noise on the other.

## The 179 skills, and how not to drown in them

`../grit-references/ui-skill-registry.md` is the index: job on the left, skill
to invoke on the right, including 87 brand design systems as a lookup.

Four are worth knowing by name without opening it:

| Skill | For |
|---|---|
| `design-taste-frontend` | Building a marketing page to a stated bar, with a finish gate that renders it in a real browser at four widths. The strongest thing installed |
| `better-interface` | One ranked report across accessibility, layout, writing, typography, colour, polish and motion |
| `emil-design-eng` | The invisible details of a component: press states, popover origin, tooltip timing, drag |
| `extract-taste` | Turning one reference into measured code: its palette by real share, its type scale with tracking, its elements with their states, as a live canvas in `taste/`. Reach for it when the brief is "in the style of X". **`grit-ui-taste` owns how it is used here**, including the rule that its `--taste-*` values are read and retyped, never imported |

Do not reinvent what is installed, and do not read the registry end to end.
Look up the row, invoke the skill, come back.

## What holds on every surface

The specialist skills carry their own standards. These apply everywhere and
are the ones that produce most findings:

**One accent.** Colours, spacing, radii and shadows from tokens. `#3b82f6`,
`p-[13px]` and `rounded-[7px]` are the signature of a screen nobody decided.

**Two font families maximum. One type scale. One `h1`.**

**Contrast computed, not assumed.** 4.5:1 for body, 3:1 for large text and UI
boundaries, against the real token values. `better-colors` measures it.

**Eight states on everything interactive**: default, hover, focus-visible,
active, disabled, loading, error, success. The last two are always the missing
ones.

**Busy is not disabled.** Greyed-out while a save is in flight reads as "you
may not", which is a lie.

**Real elements.** A `button`, not a clickable `div`. A visible focus ring.
The whole flow operable from the keyboard. 44x44 targets on mobile.

**No horizontal scroll at 375px.**

**Never invent a number**, and **never fake a brand asset**. These two are not
taste: a fabricated metric or a styled-text wordmark is a claim the business
has to stand behind. Remove it, leave a named slot, and ask.

**No em dashes in rendered copy.** Anywhere: headlines, buttons, body,
captions, alt text.

## Do not fight the framework

`apps/web` has its own palette tokens (`bg-bg-secondary`,
`text-text-secondary`, `text-accent`), which are **not** the admin's. An
unknown Tailwind utility renders nothing and reports nothing, so a component
copied across that boundary produces an invisible element and a confusing half
hour.

If a design needs a token that does not exist, add it to the token source and
then reference it. **Never inline the value and promise to tokenise it later.**

A generated project wears its own name and theme, never Grit's.

## Before you say it looks finished

Two checks, in this order, both before you report anything.

**Look at it.** Stand the app up and look at the screen in a browser at 1440
and at 375. A design described is not a design seen, and the gap between the
code you wrote and the pixels it produces is where every embarrassing miss
lives. A stale dev-server bundle will show you the old design and let you
believe it shipped. `../grit-references/working-agreement.md` is not optional
here.

**The four second test.** Open it, count to four, close it. What was it for,
what was the one action, would you trust it with a payment. An uncertain
answer is a hierarchy problem, and hierarchy is fixed by removing things
rather than by adding emphasis.

Then tab through it, check the focus ring on every stop, and turn on reduced
motion and confirm the page still makes sense, the JS animations included: the
media query does not reach a library, and that is the accessibility failure
shipped most confidently.

## Reporting a design pass

When auditing rather than building, use the report shape in
`../grit-references/craft-standard.md`: the score and grade, the surface map,
the A to K scorecard, findings grouped Critical, High and Medium with
`file:line` and a concrete fix, then the assets you need from the user, then
what you will fix and what is blocked.

**Do not start fixing until the report is approved.** The score before and
after is the point: it turns "it looks better" into a number somebody can
disagree with.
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
