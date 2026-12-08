---
name: grit-references
description: >-
  Reference material the Grit experts read on demand. Not a skill to invoke on
  its own: the other grit-* skills name the file they need and read it from
  this directory. If you are looking for what to do, use grit-build.
---

# grit-references

This directory is a shelf, not a skill. The other experts read from it rather
than carrying it all in their own instructions, which keeps each skill short
and keeps one copy of anything two experts need to agree on.

It installs beside them, so a skill at `grit-core` reaches a file here as
`../grit-references/<file>.md`, whether the pack was installed as a plugin, at
user level, or inside a project.

| File | Read by | Holds |
|---|---|---|
| `working-agreement.md` | all | The shared contract: the profile, asking, looking facts up, filing issues, verifying |
| `grit-invariants.md` | all | The parts of Grit that do not change between releases |
| `token-efficiency.md` | all | Spending context carefully |
| `git-workflow.md` | all | Committing and pushing every finished piece of work, from the first command |
| `craft-standard.md` | the UI family | The ceiling: spacing rhythm, nested radii, optical alignment, the four second test |
| `landing-page.md` | `grit-ui-landing` | The marketing page: sections ordered by the visitor's questions, the foundation, the nav, the motion system |
| `product-demos.md` | `grit-ui-landing` | Multi-step demos: beats, cause before effect, framing, the word budget, the loop |
| `anti-slop-audit.md` | the UI family | The design standard, A to K, with a score |
| `premium-details.md` | `grit-ui-dashboard`, `grit-ui-auth` | The finish: button states, which loading pattern, comboboxes, slow networks, layout stability |
| `motion.md` | `grit-ui-landing`, `grit-ui-dashboard` | Web animation, timing, reduced motion |
| `ui-skill-registry.md` | the UI family | The index to 178 installed design skills: the job on the left, the skill to invoke on the right, 87 brand systems as a lookup |
| `design-journal.md` | the UI family, `grit-ui-learn` | How a correction on a real project becomes a rule, and the three tests that stop it becoming noise |
| `taste-library.md` | `grit-ui-taste`, `grit-ui-learn` | What projects have taught these skills, where the answer is a judgement rather than a rule |
| `flat-light-mobile.md` | `grit-mobile` | The complete mobile style, tokens up |
| `store-rejections.md` | `grit-mobile` | Pre-submission checklist, Apple and Play |
| `wails-auto-update.md` | `grit-desktop`, `grit-deploy` | Desktop updates through GitHub Releases |
| `oracle-method.md` | `grit-oracle` | The method: the vocabulary, and the sixteen requirements an oracle must meet |
| `oracle-laws-go.md` | `grit-oracle` | The Go engine: the five parts in rapid, the gap check in gremlins, the traps |
| `oracle-laws-ts.md` | `grit-oracle` | The TypeScript engine: installing @tanstack/oracles and what it enforces for you |

Nine of these are distilled from posts at https://jb.desishub.com/blog:
everything above except `craft-standard.md`, `git-workflow.md`,
`grit-invariants.md`, `working-agreement.md` and the three `oracle-*.md`. When a post changes, the
reference here needs regenerating: it is a summary, not a mirror, and
nothing detects the drift.

`product-demos.md` is deliberately the judgement and not the kit. The
`stageshow` skill owns the components, the gold examples and the filming
script, and is pointed at rather than summarised, because a second copy of
an API goes stale and a second copy of a judgement does not.

The three `oracle-*.md` files are the opposite case, and each says so in its
own first lines. The method belongs to `@tanstack/oracles`, MIT, and its five
skills ship inside the npm package, so `oracle-laws-ts.md` stays thin and
points at the installed copy. `oracle-method.md` and `oracle-laws-go.md` are a
**port**, not a summary, because no Go toolkit exists upstream: the requirement
ids are upstream's so citations interoperate, and when upstream ports the
toolkit to Go, both files should be deleted rather than updated.

If you arrived here looking for instructions, you want `grit-build`.
