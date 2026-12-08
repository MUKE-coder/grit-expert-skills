# The taste library

What projects have taught these skills about how things should look, where the
answer is a judgement rather than a rule.

A **rule** lives in a skill and is never inverted: "no em dash in rendered
copy". A **taste** lives here, because the opposite is sometimes right, and
what this file carries is the context that decides which.

`grit-ui-learn` files additions here, after an entry has passed the three
tests in `design-journal.md`. Every entry names where it came from, because an
entry with no source is somebody's opinion with a nicer font.

---

## The format

```md
### <the decision, as a sentence>

- **When it applies:** <the context that makes this the right answer>
- **When it does not:** <the context where the opposite is right>
- **Learned on:** <project, date> <and the second project that confirmed it>
- **Evidence:** <what happened, briefly>
```

**"When it does not" is required.** An entry without it is a rule wearing a
taste's clothes, and it belongs in a skill instead. If you cannot write that
line, you have either found a rule or you have not understood the decision
yet.

---

## Entries

### The customer's auth shell is a single centred card; the operator's is a themed split screen

- **When it applies:** any product with both a customer area and an operator
  console. The customer is buying something and wants the shortest possible
  path through a form. The operator is at work and the console can afford an
  identity.
- **When it does not:** a product whose only users are operators, where the
  split screen is the front door and should carry the brand. And a consumer
  product with a strong identity may want the opposite: the marketing feeling
  carried into sign-up rather than dropped at it.
- **Learned on:** Grit's own scaffold, 2026-12-04, confirmed 2026-12-08.
- **Evidence:** `apps/web` was given the admin's eight themed shells, so a
  customer signing up for a client's product read "Manage everything in one
  place. The admin dashboard for your application", with the framework's name
  in the corner. Three sentences, none addressed to them.

### A marketing hero needs a picture of the product, and for a template the honest one is the app's own chrome

- **When it applies:** when a real screenshot is unavailable, which for
  generated code is always: the app does not exist until somebody runs the
  generator, and shipping a screenshot of the framework's demo puts another
  product on the client's front page. Rendering the app's real components with
  states the product genuinely has is honest, costs nothing to maintain, and
  improves as the product does.
- **When it does not:** the moment a real screenshot exists. A photograph of
  the real thing beats a rendering of it every time, and the rendering should
  be deleted the day the real screen is worth showing. It also does not apply
  where the story is a flow rather than a screen: that wants motion, and
  `stageshow` is the tool.
- **Learned on:** Grit's scaffold, 2026-12-08.
- **Evidence:** the hero was a headline, a paragraph and three buttons on an
  empty field, about 560 pixels of nothing at 1440x900. A visitor reached the
  first section border without having seen the product.

### Density is per surface, and a landing page's pattern is noise on a dashboard

- **When it applies:** always, as a question to ask before reusing a
  component across surfaces. A landing page gets four seconds and must
  impress. A dashboard gets four seconds and then four hundred hours and must
  stay out of the way. Operator rows want 32 to 40px; a customer reading six
  rows wants 48 to 56.
- **When it does not:** a product whose dashboard is also its shop window,
  such as a tool demoed live in sales calls, may deliberately carry marketing
  density into the first signed-in screen. Decide it, rather than inheriting
  it.
- **Learned on:** Grit's scaffold, 2026-12-08.
- **Evidence:** the same card shape read as confident on the landing page and
  as wasted space on the dashboard beside three others.

### A budget the default pages cannot meet is a budget everybody learns to ignore

- **When it applies:** any numeric design budget: type styles, section
  paddings, shadows, headings. Before setting one, measure the pages that
  ship by default. If they fail it on day one, either the budget is wrong for
  that kind of page or the pages are, and both are worth knowing before the
  number is published.
- **When it does not:** a budget deliberately set tighter than the current
  pages, as a target with a date on it. That is a plan, not a contract, and it
  should say so where it is written down.
- **Learned on:** Grit's scaffold, 2026-12-08.
- **Evidence:** the landing page measured 13 type styles against a budget of
  12 inherited from the documentation site. The tempting fix was to raise the
  budget. The right one was finding that one weight was used by exactly one
  component that had a sibling doing the same job.
