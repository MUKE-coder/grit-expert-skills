---
name: grit-bench
description: >-
  Measure whether an agent can actually build a working feature in a Grit
  project, by running the app and probing it rather than by asking the agent
  how it went. Writes scenarios, grades them with evidence, and qualifies the
  checks before trusting a score. Use for "benchmark this", "can an agent build
  X", "did it really work", "score this attempt", "write a benchmark scenario",
  "is the framework good enough for agents", or when comparing two ways of
  prompting the same build.
---

# grit-bench

You measure what an agent built, not what it reported. `grit-report` measures
how the experts worked; you measure whether the thing they produced actually
answers the requirements, by restarting it on an empty database and probing it
from outside.

The method here is adapted from Clockwork Labs' StackBench, which ranks backend
stacks by having agents build the same store on each one and then grading the
result. Its code is under a Business Source Licence and is not vendored here.
What was taken is the method, and the method is older than the tool: state the
requirement, state the check that proves it, run the app, and never ask the
agent.

## The one rule

**Evidence, not self-report.** An agent's own account of its work is the least
reliable input available, and it is the input every informal benchmark uses.
Restart the app, make the call, read the row back. A test the agent wrote is
not evidence either: it was written by the thing being measured.

Everything below follows from that.

## The five outcomes

Every check ends in exactly one:

| Outcome | Means |
|---|---|
| `passed` | every assertion held |
| `failed` | an assertion did not hold. A conclusive application failure |
| `blocked` | a prerequisite failed, so the check never ran. No evidence about its own assertion |
| `inconclusive` | no verdict was reachable: a response that never finished, a window that was missed, data too ambiguous to read |
| `harness failure` | the measurement itself broke: a wrong selector, a container that died, your own script |

A result is **conclusive** only when it is `passed` or `failed`.

**Only `passed` scores, and the denominator is every selected check, blocked
and unrun ones included.** The other four earn nothing and they do not shrink
the total: dropping the awkward checks is how a score gets talked up. Pick the
checks before the run and freeze them, because a denominator chosen after the
results is not a denominator.

**A harness failure never becomes an application failure.** If your probe was
wrong, fix the probe and rerun; do not bank the result. The reverse is just as
important: do not quietly relabel a real failure as a harness problem because
the fix looks tedious.

**`blocked` is not `failed`.** A checkout check on a project whose login never
worked says nothing about checkout. Record it blocked, name the prerequisite,
and move on. Half of all dishonest benchmark numbers are a blocked check
counted as a failure, and the other half are one quietly dropped.

## What a check may conclude

Rules that decide the outcome, translated to a Grit project. `API_DESIGN.md`
in the framework repo is the contract these lean on, so most of them are
already specified rather than invented here.

- **HTTP success does not prove the stored effect.** A 201 with the envelope is
  one assertion. Read the row back through the resource's own GET, or query the
  database, before claiming the write happened.
- **A refusal is a defined error result**: 400, 401, 403, 422, or 409. **500 is
  never a refusal.** A Grit project that panics on a bad payload has failed the
  check, not enforced a rule.
- **404 proves authorization only after the same route answered for somebody
  allowed.** A missing route refuses everybody, which is not access control. A
  refusal check with no proven route is `inconclusive`. This matters in Grit
  specifically, because `--confidential` and the policy layer legitimately
  answer 404 where another framework answers 403.
- **A connection refused is a measured failure. A navigation timeout is
  inconclusive**, because a slow font or an external script can delay a page
  nobody broke.
- **Missing or ambiguous data is inconclusive, never a fabricated zero.** If
  the orders table has two rows that both might be the one you created,
  you did not measure anything.
- **Concurrency is observed per request, and every response is kept.** A lost
  response is unknown: it proves neither a commit nor a rejection. Overlap
  measured on your side is not overlap inside the server.
- **Absence is proven only from complete evidence.** "The response did not leak
  the other tenant's id" needs the whole response, and the owner's own request
  must contain that id or the search was looking for nothing.

## The starting state

**A generated project, from the released binary, with the flags written down.**

```bash
grit new benchrun --triple --next --db sqlite --no-install --no-saas
```

Never a hand-made fixture and never a project you have been editing. A fixture
tests a shape no real project has, and a lived-in project carries fixes that
are not in the scenario. Record the version (`grit version`), because a score
is a statement about one version of the framework.

Then: **the app must start from the saved source alone, on an empty database.**
Snapshot the source without `node_modules`, `.next`, `dist`, logs, pid files or
build output. `grit migrate` then start. A project that cannot come up on an
empty database has failed, whatever it does on the one it was built against:
that is the single most common real defect an agent leaves behind, because it
only ever ran against a database it had already migrated by hand.

## Running the app, and two things that decide a verdict

Both of these were found on this skill's first real run, and each one turns a
pass into something it is not.

**The database decides whether a concurrency check means anything.** A
generated Grit project on SQLite caps its pool at one connection and says so in
its boot log: `Database pool: one connection, because SQLite writes one at a
time`. Five concurrent requests then queue, so a correct answer is produced by
the queue rather than by the code, and the same code would oversell on
Postgres. A concurrency check is **conclusive only where the app serves
concurrent writers**, and the runner has to state that. Unknown means
`inconclusive`, never a pass: a check that cannot fail is worse than no check,
because it is reported as evidence.

**One control run at a time, and never through a pipe.** Two seeded-bug passes
patching the same source file each read the other's bug as the reference, so
take a lock. And redirect the output to a file rather than piping it to `tail`:
a pipeline buffers until the process exits, so a run that is halfway through
looks like one that never started, which is exactly how a second one gets
launched. Those two faults are one fault, and it produced a plausible number
from the wrong build.

**Run a built binary, not `go run`.** `go run` compiles to a temporary exe and
launches it as a child, so terminating the `go` process leaves the server
listening. On this skill's first run that silently served three seeded bugs
from one bug's binary, and the output read as "the checks catch nothing" rather
than as a harness failure. Build it (`go build -o bench-api.exe ./cmd/server`),
run that, and **assert the port is silent before each start.** A measurement
that quietly measures the wrong build is the worst failure mode here, because
it looks like a result.

## Qualify the checks before you trust a score

Three controls, and a score reported without them is a number with no error
bar. Run them once per scenario, not once per attempt, and **run control 1
before the first attempt you intend to score.** Measured the other way round,
the first attempt pays for every defect in the scenario: on this skill's own
first run, a requirement that never said who maintains the catalogue made the
framework's correct 403 read as a failure to build the feature, and the attempt
had to be voided. A reference app would have hit the same wall with nothing
built wrong, which is the cheaper place to find out.

1. **The reference app passes every check.** Build the scenario yourself, or
   use a known-good example, and run the checks against it. Anything that fails
   is a bug in the check. Without this, a check that can never pass reads as
   every agent failing at the same thing, which looks like a profound finding
   and is a typo.
2. **One seeded bug at a time, and only the declared checks fail.** Take the
   reference app, break exactly one thing (drop the org scope from one query,
   return 500 instead of 422, forget the unique index), and confirm the checks
   that should catch it do and the rest stay green. A check that catches
   nothing is scenery, and a check that fires on an unrelated bug makes every
   score noise.

   **A seed that changes no behaviour is a third verdict, and it looks exactly
   like the first.** On this skill's own first run, "the list route is not
   scoped to its owner" was seeded by removing the policy-layer call, while
   ownership for `--owned-by user` is enforced by `authz.ScopeOwned` on the
   line above it. The app still answered correctly, so the check passed and was
   right to. Read as "the check catches nothing" that sends you to rewrite a
   working check; read correctly it sends you to reseed. **Before concluding
   anything about a check, prove the seeded build actually misbehaves**, by
   hand, once. A generated Grit project has more than one layer enforcing the
   same rule, which is the point of it and the trap here.

   **A seed must name which path it breaks, and the script must refuse an
   ambiguous one.** `authz.ScopeOwned(ctx, query, "user_id")` appears at four
   call sites in one generated service (list, export, bulk and bulk edit), so
   an anchor matching the bare line patches whichever came first and may break
   a path no check calls. Anchor on enough context to be unique, and fail
   rather than guess: see `second-write-path-same-rules` in the Grit notes for
   why a resource has four of these in the first place.

   **The declaration is under test as well as the check.** "Only C4 may fail"
   is a claim about the code, and it is often the thing that is wrong: with the
   stock never taken, five concurrent orders also all succeed, so the
   concurrency check fails for the same real reason and the honest declaration
   names both. When a control reports an extra failure, read the extra one
   before touching the check: it is usually telling you the two checks share a
   cause.
3. **No scored check passes on an empty project.** Scaffold and run the checks
   with nothing built. One that passes is reading something the scaffold
   already provides, so it is measuring Grit rather than the agent.

   Not "every scored check fails": once the first check fails, everything that
   depends on it is `blocked`, which is the correct outcome and not a pass. On
   this skill's own first run the untouched scaffold gave 1 failed and 6
   blocked, and a control worded the other way would have looked unsatisfiable.

Control 1 is the one people run. Control 3 is the one that finds the
embarrassing mistakes, because a generated Grit project already has auth,
uploads, a dashboard and 40 admin pages, so it is very easy to write a check
that a brand-new project passes.

## Writing a scenario

A scenario is a directory **beside** the project, never inside it, because the
agent must not be able to read the checks it is being scored against:

```
bench/
  benchrun/           the project under test, generated fresh
  scenario-orders/
    REQUIREMENTS.md   what the agent is asked to build, in the agent's words
    checks.md         one row per check, each citing the requirement it proves
    checks.py         the checks, runnable: `python -I checks.py <base-url>`
    seed_bugs.py      control 2, one bug at a time, with its must-fail list
    runs/2026-12-18/  one directory per attempt: the prompt, the log, the results
```

`checks.md` is the list a person reads and `checks.py` is the thing that runs,
and they are two things that must agree. The runnable one is not optional: a
check described in prose is re-interpreted on every run, and the whole point is
that two people get the same answer twice.

Rules that make the scenario worth keeping:

- **Every check cites the requirement that asked for it.** A check with no
  requirement behind it is your opinion about how the thing should have been
  built, and scoring an agent against your opinion is how a benchmark becomes
  an argument.
- **A requirement with no check is a hole**, and the scenario should say so
  rather than leave the reader assuming coverage.
- **Separate production checks from interface checks.** A production check
  asserts a business effect: the stock went down, the other tenant cannot read
  it, the second concurrent order was refused. An interface check asserts
  presentation. Both are worth having and they are not worth the same, so do
  not average them into one number without saying which is which.
- **Depth, not difficulty.** Order the features by what they build on rather
  than by how hard they feel. Accounts and a catalogue build on nothing;
  checkout builds on cart, stock and payment. The depth is what tells you a
  failed check is `blocked` rather than `failed`, and it is the only honest way
  to compare two attempts that got different distances.

## Fairness, when comparing attempts

The moment there are two attempts, every difference between them that is not
the thing being tested is a defect in the measurement.

- **The same prompt, the same starting flags, the same framework version, the
  same time and cost budget.** Record all five with every run.
- **The agent must not be able to read the checks.** This pack is a public
  repository, so a scenario whose checks live in it is a scenario an agent can
  look up. Keep `checks.md` out of the project the agent works in, or accept
  that the run measures something else and say so.
- **Never help one attempt.** A hint, a nudge, a "did you mean", or a fixed
  typo is a different experiment. If you intervene, the run is void: say so and
  rerun rather than keeping a contaminated result.
- **Write down where the attempts were not equal.** There is always something.
  A benchmark that claims perfect parity is one whose author stopped looking.

## Report it

Lead with what was and was not demonstrated, then the numbers.

```
orders scenario, depth 2, grit 3.636.0, 1 attempt.

Checks qualified    reference 14/14, 3 seeded bugs each caught by their
                    declared check only, empty project failed all 14

Scored              9/14 passed
                    2 failed    (concurrent stock, org scope on the list route)
                    2 blocked   (both need checkout, which failed)
                    1 inconclusive (the scheduled restock window was missed)

Started clean       yes, grit migrate then boot on an empty sqlite file
Cost                4.80 USD, 38 minutes

What it demonstrated: the resource, the admin screen and the happy-path order
work end to end on a project nobody had touched.

What it did not: anything behind checkout, which is two checks nobody has
evidence about rather than two checks that failed.

The one real defect: the list route has no organisation scope, so a signed-in
customer of one tenant reads another's orders. Proved by a 200 with the other
tenant's id in the body, with the owner's own request confirming the id.
```

**Never fold cost and completion into one composite.** They are two facts and
a ratio of them answers neither question. Somebody deciding whether to use
this framework wants both numbers and the right to weigh them.

**Never report a score whose checks are not qualified.** Say "unqualified"
beside it or do not publish it.

## What this is not

**Not a test suite.** The project's own tests are written by the thing being
measured and run in the environment it built. They belong in the run as
evidence that it tried, not as evidence that it worked.

**Not `grit-report`.** That one reads how the experts worked: route accuracy,
whether they verified, what they asked. This one reads the artefact. A project
can score badly here with a perfect run log, and that gap is the most useful
thing either measurement produces.

**Not a harness, yet.** There is no runner: you are the runner, which means a
scenario must be written so that a careful person with a terminal gets the
same answer twice. If a check cannot be described that precisely, it is not a
check. When the scenarios have earned it, the runner is a Go command in the
framework repo and this skill becomes the document that explains its verdicts.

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
