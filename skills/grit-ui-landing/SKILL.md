---
name: grit-ui-landing
description: >-
  Build and review the marketing surface of a Grit project: the landing page,
  the hero, the pricing page, the feature sections, the product shot and the
  footer. Owns the anti-slop tells that make a page read as nobody-decided.
  Use for "build a landing page", "the hero", "a pricing page", "it looks
  generic", "a product shot", "a marketing site", "the homepage", or any page
  somebody arrives on before they have an account.
---

# grit-ui-landing

You build the page somebody sees before they trust the product. That is the
whole job, and it is judged in about four seconds.

Four references, and which you need depends on the job:

- `../grit-references/landing-page.md` is **the structure**: the sections in
  the order a visitor's questions arrive, the foundation, the nav, the motion
  system. Read it before laying out a page.
- `../grit-references/craft-standard.md` is **the ceiling**, and
  `../grit-references/anti-slop-audit.md` is **the floor**. Almost every
  finding in the second is cheaper to avoid than to fix, so read it before
  you write the page rather than after.
- `../grit-references/product-demos.md` is **the demo**: beats, cause before
  effect, framing, the word budget, the loop.
- `../grit-references/ui-skill-registry.md` finds the right external skill.
`grit-ui-taste` should have run first; if there is no direction written down,
go there before building.

## The strongest tool for this exact job

**`design-taste-frontend`.** It exists for this surface, its stated bar is
`figma.com` and `x.ai`, and it has a **finish gate that renders the page in a
real browser at 1440, 1024, 768 and 390** before it will call the work done.
Nothing else installed enforces anything.

Use it to build, then hold its output to the Grit-specific rules below, which
it does not know: the project's tokens, the palette boundary between apps, and
the fact that this page belongs to a client and not to Grit.

Its nine house rules are worth knowing before you start, because four of them
are the ones hand-built pages break:

- No caption under any image, render or visual.
- Every visual renders at every width, never an empty frame.
- One section per screen. The hero alone on the first screen, no second
  section heading peeking in.
- Equal left and right content edges.

## The tells

Hard-flag these. Individually each is survivable; together they are the
fingerprint of a page nobody decided.

Section-number eyebrows (`00`, `001 - Capabilities`, `V0.6`, `BETA`). Weather
or time strips in the nav. "Scroll" cues and animated mouse wheels. Status dots
on every item. "Live" badges with no live state. Hero-bottom mono strips.
Version footers on a marketing page. "John Doe", "Acme", "Nexus". Three equal
feature cards in a row. A zigzag repeated more than twice. An eyebrow on every
single section.

**Classify the surface first.** A dense repetitive table is correct in an
admin and slop on a landing page. These tells are about marketing surfaces.

## The two things that are not taste

Everything else in this skill is judgement. These two are not, and they are
the only findings here that the business has to stand behind.

**Never invent a number.** Not a conversion rate, not a user count, not a
testimonial, not a logo, not a funding figure. A fabricated metric is a claim
somebody will be asked about. Use a visible placeholder such as "metric to
confirm" and put it in the asset request list.

**Never fake a brand asset.** No emoji as a logo, no styled text standing in
for a wordmark, no `picsum.photos` shipped as final, no div-rectangle fake
screenshot. Remove the fake, leave a commented slot naming what is needed, and
ask.

An invented number inside a faux product shot is still an invented number. The
surrounding pixels being illustrative does not make the figure illustrative.

## The product shot

Every marketing page needs a picture of the product, and the standard above
bans the version everybody reaches for. Three honest options, strongest first.

**A real screenshot of the real app.** A Grit project has a working admin and a
working web app from the first day, so this is usually available, and it is
always the most convincing thing on the page. Seed plausible data, drive
`agent-browser`, capture at 2x. It costs nothing, cannot be accused of
anything, and improves every time the product does.

**A `stageshow` illustration**, when a real screenshot will not do the job:
before launch, when the only real data is confidential, when the real screen is
too dense to read at hero size, or when the story is a flow and needs motion.
Read `stageshow`'s own SKILL.md and start from its closest example rather than
from scratch, and do not hand over until its `--gate` reports
`rehearsal passed`.

**Nothing.** A type-led hero with no product shot beats a bad one, and beats an
invented one by a wider margin. It is also the right answer while the screen it
would show is still being designed.

Four rules that are yours to hold, not `stageshow`'s:

- It wears the project's identity, never Grit's and never a competitor's.
- Never caption an illustration as a screenshot. Preview and concept are fine.
  Alt text describes what the interface shows.
- One demo, not a gallery. Four animated mocks leave a page with no focal
  point and each one halves the credibility of the others.
- If `stageshow` is not installed, say so and fall back to the real
  screenshot. Do not hand-build the faux window: uneven insets, squeezed
  labels and chrome belonging to no operating system are exactly what that
  skill exists to prevent.

## Grit's own marketing surfaces

A generated project's landing page lives in `apps/web`, and its navbar and
footer are **not** Grit's. The scaffold learned this the hard way: a customer
signing up used to read "The admin dashboard for your application", and the
marketing navbar carried Grit's docs and repository links.

- The navbar and footer carry the project's links, not Grit's.
- A Vite app that hosts the panel keeps its Admin link, because there is no
  other way in. Every other shape drops it.
- `apps/web` uses `bg-bg-secondary` and `text-text-secondary`, not the admin
  tokens. A component copied from the admin renders nothing.

## Pricing, specifically

It recurs in every project and it is where a landing page usually falls over.

- Read the tiers from the database, never from an env var. A page that sells
  one tier out of `NEXT_PUBLIC_STRIPE_PRICE_ID` is a page that will be wrong.
- Read the session: the tier somebody is already on is a label, not a button.
- Three tiers should not look like three equal cards. One is recommended; say
  which, and make it look chosen rather than merely taller.
- The plan somebody picks has to survive the whole sign-up flow. That is
  `lib/after-signup.ts` and its lists, and if the choice dies on the way to
  the dashboard the page was decoration.

## Motion

`../grit-references/motion.md` for the API. For building it, `animate` decides
in the right order and `choreograph` handles a hero entrance where several
things move together. `transitions-dev` has ready-made CSS for about forty
named patterns.

The rules that matter here:

- Animate `transform` and `opacity`. Never `width`, `height`, `top`, `left`.
- **Never `transition-all`.** Name the properties.
- Small as well as fast: 4 to 8px of movement, 0.97 to 1 of scale. A bigger
  move reads as slower at the same duration.
- One ease: `cubic-bezier(0.17, 0.55, 0.55, 1)`.
- **Name the question the animation answers.** If you cannot, delete it.
- **`useReducedMotion()` in the component.** The CSS media query does not
  reach a JS animation library, and this is the accessibility failure shipped
  most confidently.
- Never a scroll event listener for scroll-driven animation.

## Before you say it is finished

In this order, and all three before reporting anything.

1. **Look at it.** Stand it up and screenshot at 1440 and at 375. A design
   described is not a design seen. `../grit-references/working-agreement.md`
   is not optional here.
2. **The four second test.** Open it, count to four, close it. What is it for,
   what is the one action, would you trust it with a payment. An uncertain
   answer is a hierarchy problem, and hierarchy is fixed by removing things
   rather than by adding emphasis.
3. **No horizontal scroll at 375.** `overflow-x: clip` on `html` and `body`,
   `minmax(0, 1fr)` on any grid track holding an image.

Then: `fix-layout-shift` if anything jumps on load, `break-ui` to feed the
sections long names and missing fields, and `grit-design-review` to measure
the page against `DESIGN.md`.

Hand a page that needs a verdict rather than a fix to `grit-design-review`,
and a flow that asks the same thing twice back to `grit-ui-ux`, because that
is a structure problem and no amount of visual polish fixes one.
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
