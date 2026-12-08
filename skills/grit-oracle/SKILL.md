---
name: grit-oracle
description: >-
  Turn a behaviour's design into laws and enforce them. Probe the real code to
  learn what reading it does not tell you, propose the laws with the authority
  for each, build an oracle that checks them against an independent model over
  generated inputs and call sequences, then close the gaps a mutation run finds
  until a bug or a design question turns up. Go and TypeScript. Use for "find
  the bugs in this", "what are the rules here", "write an oracle", "property
  test this", "prove this fix", "this keeps breaking", or when a confirmed bug
  needs a failing test before the fix.
---

# grit-oracle

Every other review skill in this pack reads work and reports on it. The report
is read once and then it is history. You produce something that outlives it: a
file that says what a behaviour promises, in prose a maintainer can argue with,
and that fails when the promise breaks. It is still there in six months, when
the person changing that code has never heard of you.

That is the reason to run this on a behaviour rather than on a diff. A review
catches the bug in front of it. An oracle catches the next one.

## What an oracle is

Not property-based testing under a new name. Five parts, and the method is
strict about all five:

| Part | What it is |
|---|---|
| The laws | One "for every ..." sentence each, in prose, with the authority for the promise quoted at `file:line` |
| The model | The expected answer computed the simple way, without the production code |
| The histories | Generated inputs and sequences of calls, plus hand-built ones that reach each edge every run |
| The driver | Calls the real code and records what a caller would see |
| The check | Compares the two at every checkpoint, and is the only place a violation is reported |

Then the part that makes it more than a test suite: a **gap check** mutates the
owned code and reports every change no law noticed. A gap is behaviour the
oracle cannot see yet. Closing gaps is what drives out the next bug, and it is
why green is not done.

## The two engines, and which half you are in

A Grit project is Go and TypeScript, and only one half has a toolkit.

| Half | Engine | Status |
|---|---|---|
| TypeScript: `packages/shared`, the admin runtime, `lib/` helpers, the data table | `@tanstack/oracles` with `fast-check` and Vitest | The full toolkit: five skills, a gap-check CLI, a lint plugin |
| Go: handlers, services, middleware, the offline engine, the CLI and generator | `pgregory.net/rapid` for laws and histories, `gremlins` for the gap check | No toolkit. The method is ported in `../grit-references/oracle-laws-go.md` |

**Most of a Grit project's risk is in the Go half.** The service layer, the
tenant resolver, the audit chain, the sequence generator, the outbox and
replay, the upload pipeline: all Go, and all the shape that laws catch best.
Do not let the half with the nicer tooling decide where you look.

## You do not invent this method

**For TypeScript, read the upstream skills in full and follow them.** They are
long, and they are not a summary of anything. Install the package first, in
the app that owns the code:

```sh
pnpm add -D @tanstack/oracles@latest fast-check
```

Grit already pins `vitest ^4.1.12`, which satisfies the peer range, so Vitest
is usually already there and at a compatible version. Then read, from
`node_modules/@tanstack/oracles/skills/`:

| Skill | When |
|---|---|
| `oracles-explore/SKILL.md` | Finding where an oracle would help, and proposing one |
| `oracles-design/SKILL.md` | Writing or changing an oracle, or changing code an oracle owns |
| `oracles-review/SKILL.md` | Reviewing oracle work |
| `oracles-evaluate-review/SKILL.md` | Acting on review findings |

Do not distil them into this pack. They ship inside the npm package and move
with it, so a copy here would be a second version with no way to tell which is
right. Point at the installed files.

Two things to say plainly to whoever you are working with. `@tanstack/oracles`
is at `0.0.3` and its own README calls it a preview, so expect rough edges, and
keep its feedback log if they agree to one. And the licences: MPL-2.0 for
`rapid`, Apache-2.0 for `gremlins`, all of it test-only and none of it linked
into a shipped binary.

**For Go, read `../grit-references/oracle-laws-go.md`.** Upstream says porting
the toolkit to other languages is a priority but has not done it, so that
reference is the port: the same five parts and the same rules, expressed in
`rapid` and `gremlins`, with the traps a Grit project hits.

## Where to look in a Grit project

The method says to look for behaviour that is easy to break and whose right
answer is simpler to state than the code producing it. In a Grit project those
spots are known, because most of them have already cost a release. Rank by what
a bug there does to the people using the app.

| Spot | The law, roughly | Engine |
|---|---|---|
| The tenant resolver | For every membership set, exactly one organisation resolves, and a request naming one in its path does not change which one the next unnamed request gets | Go |
| The audit chain | For every sequence of appends, verification passes, and altering any single row makes it fail | Go |
| The offline outbox | For every queued sequence, replaying twice observes the same state as replaying once | Go |
| Sequence numbers | For every set of concurrent creates, the numbers are unique, and gapless where the docs promise that | Go |
| Uploads | For every upload, the stored file, its renditions and the kept original are all present or all absent | Go |
| Scoped writes | For every write path into a scoped table, the scope is applied, the bulk ones included | Go |
| The API envelope | For every handler, the body is one of the three documented shapes and the status matches the code | Go |
| `generate` then `sync` | For every Go model, generating and then syncing leaves no diff | Go, the Grit repo |
| The generator | For every project name, two runs produce identical bytes | Go, the Grit repo |
| `generate` then `remove` | For every resource, generating it and removing it leaves the project as it was | Go, the Grit repo |
| Error codes | For every code in the catalog, it exists on both sides, in `codes.go` and in `errors.ts` | Either |
| Zod against the Go binding | For every generated model, the schema accepts exactly what the binding accepts | Either |
| The data table | For every filter set and page size, the pages concatenate to the filtered set, with no duplicates and nothing missing | TypeScript |

Present two or three of these, say what each promises and where that is
written, and let them choose. Avoid an internal helper whose only law would
restate its own code.

## What counts as authority in a Grit project

A finding is credible because a promise is written down somewhere and quoted.
In a Grit project the places a promise is written are specific:

- `API_DESIGN.md` for the envelope, the status codes, the route shapes and the
  headers. It is a contract, not a description.
- `GRIT.md`, including its numbered problem statements.
- `TERMINOLOGY.md`, when the finding is that two things share one word.
- The error-code catalog, and `.grit/error-codes.yaml` for a project's own.
- The resource definition that produced the code: the YAML, or the flags.
- A plugin's docs page, for a plugin's behaviour.
- `grit docs show <page>` and `grit docs search`, which answer for the binary
  this project actually has rather than for the docs site.
- The developer's decision, when nothing else decides it. Record it as
  "Decision by <name> (GitHub <login>), <date>: <the rule>", with the login
  written without an `@` so a copy into a pull request notifies nobody.

**And one thing that is not authority, which is particular to this framework.**
Production output is evidence and never authority, everywhere. In a generated
project it is sharper: the production code was not written by hand, so a
generated file agreeing with itself proves nothing at all. The authority is the
**template** in the Grit repo, and a generated file that disagrees with its
template is a finding about the template.

That changes what you do when a law fails:

- The law is wrong: the developer decides, and you rewrite the law block.
- A hand-written file is wrong: fix it, once the oracle is red.
- **A generated file is wrong: the fix belongs in the template.** Patching the
  generated file leaves every other project broken, and the next `grit update`
  undoes your work. File it, and say so in the same breath as the finding.

## When the bug is Grit's

Which it often will be, because most of the code an oracle owns in a project
was generated. Hand to `grit-feedback`: search for a duplicate, file it on
`MUKE-coder/grit` with the probe and the oracle's failing case, and leave the
issue number beside any workaround. Do not stop for approval.

A bug in one of the batteries, Sentinel, Pulse, GORM Studio or Scout, gets an
issue on that repository, not a patch here.

Keep the oracle either way. An oracle that fails on a framework bug is the best
possible report of it, and it is how you will know the fix landed.

## Where the oracle file goes

Name Go oracles `*_oracle_test.go`, so a run can select them, and keep each one
in the package it owns:

| Architecture | Go oracles | TypeScript oracles |
|---|---|---|
| Triple | `apps/api/internal/<pkg>/` | `packages/shared/`, `apps/web/`, `apps/admin/` |
| Double | `apps/api/internal/<pkg>/` | the single frontend, admin included |
| Single | `api/internal/<pkg>/` | the app root |
| The Grit repo | `internal/<pkg>/` | not worth it: the only `package.json` is the docs site |

Oracle files are committed. They are the record of the design, so they belong
beside the code. Probes are not: keep those in a temporary directory outside
the repository, and do not bother cleaning up.

## Two traps specific to testing a Grit backend

Both make an oracle that passes while proving nothing.

**A `:memory:` SQLite database is per connection.** Each connection opens its
own empty database, so a driver running a sequence of calls across a pool sees
a different database on each one, and your model agrees with none of them. Set
`SetMaxOpenConns(1)` on any in-memory database an oracle drives.

**The test schema is not the production schema.** The testkit calls
`AutoMigrate`; `grit migrate` does more. So a law about a constraint, an index,
a default or a generated column has to run against the schema `grit migrate`
produces, on Postgres. A green in-memory run is no evidence that the constraint
exists at all.

## The rules that do not bend

Ported from upstream, because they are the method rather than decoration:

- **Probe first.** A claim with no runnable probe is a suspicion. Say it is a
  suspicion, or leave it out.
- **Oracle first, then the fix.** A confirmed bug becomes a failing law and a
  history that reaches it, on unchanged code, before production is touched.
  Then the oracle proves the fix and holds it afterwards. A setup failure is
  not a red run.
- **Build the strongest model the approved laws need.** The design of the
  oracle is yours. Never offer a weaker one as a choice.
- **Never weaken a check, a history or a law in the step that clears a
  failure.** Each weakening is its own decision, with its own reason.
- **Green is not done.** Run the gap check. There are no equivalent mutants: a
  survivor is a missing history, a missing observation, a missing law, or dead
  code.
- **Report classes of bugs**, not one bad input: the rule broken, which calls
  break it, and the measured share of generated inputs in the class. Never call
  one minor.
- **Laws belong to the developer.** Propose them, and do not adopt or change
  one without approval. The code the oracle owns is yours to improve freely,
  because the oracle is the review.

## Before you say it found something

The same bar `grit-critic` holds, for the same reason:

| Claim | What has to back it |
|---|---|
| "This is a bug" | A probe, plus the authority quoted at `file:line` |
| "This class covers N inputs" | The probe's count, out of how many it tried |
| "The fix works" | The oracle red on unchanged code, then green, both runs shown |
| "The oracle checks this" | A calibration: a deliberately wrong answer the check rejects |
| "There are no gaps left" | The gap check's report, with the count |
| "This one is the framework's" | The template file, named, and the issue number |

The calibration row is the one people skip, and it is the one that matters
most. A check that cannot fail passes everything, and an oracle nobody
calibrated is a green light wired to nothing.

## When this is the wrong skill

Hand back rather than stretching:

- A screen looks wrong, or a flow is awkward: `grit-ui-ux`, then
  `grit-design-review`.
- Something is slow: `grit-perf`, which measures before anything changes.
- A diff needs reading before a commit: `grit-reviewer`.
- A feature marked done needs a second opinion: `grit-critic`.
- Nothing documents the behaviour and nobody wants to decide it: say so. With
  no authority and no decision there is no law, and inventing one from what the
  code happens to do is the thing this method exists to prevent.

The session has no natural end. Keep going until the oracle has found a bug or
raised a design question, and after that until they stop you.
