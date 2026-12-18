---
name: grit-ui-dashboard
description: >-
  Build and review the signed-in surface of a Grit project: the customer
  dashboard, stat tiles, panels, tables, charts, filters, and the empty,
  loading and error states everybody skips. Owns density, which is the
  decision that separates an operator tool from a brochure. Use for "build the
  dashboard", "stat cards", "a data table", "add a chart", "the dashboard
  looks empty", "too much on this screen", or any screen somebody sees after
  signing in.
---

# grit-ui-dashboard

You build the screen somebody looks at every day. A landing page gets four
seconds and has to impress. A dashboard gets four seconds and then four
hundred hours, and has to stay out of the way.

That inverts most of the advice written for marketing pages. Here, calm beats
striking, and the same card that sells a product on a homepage is noise on a
dashboard.

Read `../grit-references/craft-standard.md` and
`../grit-references/premium-details.md`, which is where the dozen components
that actually differ between ordinary and premium are specified with numbers.
`../grit-references/ui-skill-registry.md` finds the right external skill.

**Scope.** The customer-facing dashboard in `apps/web` is yours. The **admin
panel is not**: it has a design system already and `grit-admin` owns it,
including resource definitions, the data table, the form builder and the
widgets. If the work is an admin resource screen, go there.

## The question a dashboard answers

A screen answering a question is a design. A screen showing the data is a dump.

Before building, answer three things, from the project profile if it already
answers them:

1. **Who is looking at this, and what are they trying to find out?**
2. **What is the one action?** If you cannot name it, the screen has no focal
   point yet and no amount of spacing will give it one.
3. **What does it look like with no data, and with far too much?**

The third question is the one that decides whether this screen is any good,
and it is always answered last, which is why dashboards usually look broken in
exactly those two states.

## Density is the decision

Named in `DESIGN.md` by `grit-ui-taste`, applied here. Three things, each a
number:

- **Row height**, and therefore how many rows fit a screen. An operator
  scanning two hundred rows wants 32 to 40px. A customer reading six wants 48
  to 56. Picking one and using it everywhere is the point.
- **Card padding**, and the nested radius rule: an inner radius is the outer
  minus the padding, or the corners look wrong and nobody can say why.
- **How much the screen holds before it splits.** A dashboard with eleven
  tiles has no hierarchy. Four is usually the answer, and the fifth thing
  belongs on its own page.

`linear`, `vercel`, `railway` and `planetscale` are the dark shelf for a dense
operator tool. `stripe`, `mercury`, `ramp` and `retool` are the shelf for
figures a customer has to trust. Take the density and the restraint, leave the
colours and the brand.

## Grit's own dashboard pieces

A `--saas` project ships a real dashboard, and it has extension points. Use
them rather than rewriting:

- `components/dashboard/stat-tile` and `components/dashboard/panel` are the
  two primitives. A new tile is a `stat-tile`, not a new card component.
- Plugins add cards at the `grit:dashboard-stats` and `grit:dashboard-panels`
  markers. **A plugin never overwrites the dashboard page**; it injects at a
  marker. If you find yourself replacing the file, the design is wrong.
- `apps/web` uses `bg-bg-secondary`, `text-text-secondary`, `text-accent`.
  These are **not** the admin tokens. An unknown Tailwind utility renders
  nothing and reports nothing, so a component copied from the admin produces
  an invisible element.

## The states everybody skips

Eight on everything interactive: default, hover, focus-visible, active,
disabled, loading, error, success. Error and success are the two always
missing.

Four on every data surface, and these are the dashboard's own:

**Empty, first run.** Not "No data". A new account's dashboard is the first
impression of the product working, and an empty table is the most common place
a good product looks broken. Say what goes here, why it is worth having, and
give the one action that fills it. A machine that has already been used cannot
reproduce a first-run state, so seed a fresh account to see it.

**Empty, filtered.** Different message, different action: the data exists, the
filter excluded it. Offer to clear the filter. Showing the first-run empty
state here tells somebody their data is gone.

**Loading, chosen by the wait.** Under 300ms show nothing, because a spinner
that flashes is worse than no spinner. A known shape gets a skeleton at the
real dimensions. An action gets a busy button. When a filter changes, fade the
previous results to 60% rather than emptying the screen, so the page does not
jump and then jump back.

**A skeleton mirrors the shape, not only the height.** Right dimensions and
an empty inside is not a skeleton, it is a blank card, and beside three
filled tiles it reads as one that failed rather than one that is loading.
Give it the bars the real thing has: the label, the icon's square, the
figure, the hint. The test is whether somebody reviewing the page mistakes
it for a bug, and an empty rectangle passes that test for the wrong reason.

**Error, with a way out.** Which request failed, in words, and a retry. A
dashboard tile that fails silently reads as a zero, and a zero is a fact.

**Busy is not disabled.** While a save is in flight, greyed-out reads as "you
may not", which is a lie. Keep the colour, swap the icon for a spinner, set
`aria-busy`, and change the label from Save to Saving.

## Tables and filters

The table is where a dashboard is won or lost.

- A dropdown past about eight options is searchable, and under six does not
  show the search box. A native `<select>` with forty items is a scroll wheel.
  See the combobox section of `premium-details.md`: the WAI-ARIA pattern, the
  portal, and the flip when there is no room below.
- A column of figures is right-aligned and tabular-figured, or the digits do
  not line up and the whole column reads as sloppy.
- Long text truncates with a title, not with a wrapped third line that makes
  one row twice the height of its neighbours.
- The page count and the rows have to agree. Grit's `meta` carries `total`,
  `page`, `page_size` and `pages`, and a client that trusts `pages` while
  `total` says otherwise shows an empty last page.
- Sorting needs a stable tiebreaker or rows move between pages. Grit's
  `paginate` handles this; a hand-written query does not.

## Charts

Load the `dataviz` skill before writing the first line of chart code. It
carries the form heuristic, the colour formula with a runnable validator, and
the rule set for legends, axes and tooltips, and it is the difference between
charts that read as one system and charts that read as several libraries.

Then two Grit-specific things:

- A chart's colours come from the project's tokens, not from the chart
  library's defaults. The library's defaults are the fastest way to make a
  dashboard look like a demo.
- A stat tile is not a chart. A number, its label, and at most a sparkline and
  a delta. A tile with a legend is a panel that has not admitted it yet.

## Non-negotiables

One accent. Colours, spacing, radii and shadows from tokens: `#3b82f6`,
`p-[13px]` and `rounded-[7px]` are the signature of a screen nobody decided.
Two font families maximum, one type scale, one `h1`. Contrast computed against
the real token values, not assumed. Real elements: a `button`, not a clickable
`div`; a visible focus ring; the whole flow operable from the keyboard; 44x44
targets on mobile. No horizontal scroll at 375px. No em dashes in rendered
copy.

## Before you say it works

1. **Look at it**, at 1440 and at 375, with real data, with no data, and with
   far too much. `../grit-references/working-agreement.md`.
2. **Tab through it.** Every stop has a visible focus ring.
3. **Reduced motion on**, and the page still makes sense, including the JS
   animations, which the media query does not reach.
4. `break-ui` with long names, missing fields, huge counts and non-Latin text.
5. `fix-layout-shift` if anything moves after load. A dashboard where the
   button shifts right before you click it is the worst version of this.
6. The checklist at the end of `premium-details.md`, which is thirteen lines
   and is where the difference between working and finished lives.

Hand over: a verdict to `grit-design-review`, an admin screen to
`grit-admin`, a slow-but-correct screen to `grit-perf` which measures first,
and a flow that asks the same thing twice back to `grit-ui-ux`.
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
