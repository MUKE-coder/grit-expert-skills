# Oracles in Go

`grit-oracle` reads this. It is the port of the oracle method to the Go half of
a Grit project, which is where most of the behaviour worth a law lives.

The method itself is in `oracle-method.md`: the vocabulary and the sixteen
requirements, with the `ORC-NNN` ids to cite. Read that first. This file is the
engine: the same five parts and the same requirements, expressed in two Go
tools. Upstream's own README says porting the toolkit to other languages is a
priority but has not happened, so everything here is ours to maintain until it
does.

**You do not edit production from here.** An oracle goes red on unchanged code,
the finding is logged, and the expert who owns that code makes the fix. Then
you rerun for green. `grit-oracle` has the handover table.

| Tool | Does | Licence |
|---|---|---|
| `pgregory.net/rapid` | Generated inputs and call sequences, automatic minimisation, replay of a failure | MPL-2.0 |
| `gremlins` | The gap check: mutates the code and reports every change no test noticed | Apache-2.0 |

Both are test-only. Neither is linked into a shipped binary.

```sh
go get -t pgregory.net/rapid
go install github.com/go-gremlins/gremlins/cmd/gremlins@latest
```

On Windows `winget install gremlins` also works, and there is a Docker image.
Gremlins is `0.x`, so its flags can change between minor releases: check
`gremlins unleash --help` against what you read here before you trust a flag.

## The five parts, in Go

| Part | In Go |
|---|---|
| The laws | The file's opening doc comment, in prose, with the authority quoted at `file:line` |
| The model | A plain Go type with the expected state and a pure step function. It never imports production |
| The histories | `rapid` generators, drawn inside `rapid.Check`, plus `t.Repeat` for a sequence of actions |
| The driver | The action bodies, which call the real code and record what a caller would see |
| The check | The `""` action of `t.Repeat`, which rapid runs after every step, plus the per-action comparison |

The `""` action is the piece that makes this an oracle rather than a property
test. Rapid runs it after every single action in the sequence, so it is the
checkpoint check, and it is the only place a violation is reported.

## A pure-function oracle

The shape, not a drop-in: the import path is your project's.

```go
// This oracle owns the slug a resource gets from its title, checked on the
// string Slugify returns. It owns internal/slug/slug.go#Slugify.
//
//	Slugify("Hello, World!")        // -> "hello-world"
//	Slugify(Slugify(title))         // -> Slugify(title)
//	Slugify("  --Already-Done--  ") // -> "already-done"
//
// The hook: two titles that differ only in punctuation must not collide,
// because the slug is a lookup key. "A/B" and "A-B" both reduce to "a-b".
//
// Laws, with their authority:
//
//  1. For every title, the slug contains only lowercase letters, digits and
//     single hyphens, and starts and ends with neither. (docs/resources.md:88)
//  2. For every title, Slugify is idempotent. (docs/resources.md:91)
//  3. For every title, Slugify returns without panicking.
//
// How the oracle knows: the model derives the expected slug from the title's
// runes alone, so it never reads the production code. The histories draw from
// printable graphemes and include the punctuation-only and empty cases, which
// are where the trailing-hyphen rule is easy to get wrong.
//
// Limits: a title of only punctuation has no documented answer, so law 1 is
// stated for titles with at least one alphanumeric rune.
package slug_test

func TestSlugifyOracle(t *testing.T) {
	rapid.Check(t, func(t *rapid.T) {
		title := rapid.StringOf(rapid.RuneFrom(titleRunes)).Draw(t, "title")

		got := slug.Slugify(title)

		if want := modelSlug(title); got != want {
			t.Fatalf("law 1: Slugify(%q) = %q, model says %q", title, got, want)
		}
		if again := slug.Slugify(got); again != got {
			t.Fatalf("law 2: not idempotent: %q then %q", got, again)
		}
	})
}
```

`modelSlug` is the model. It lives in the test package, it is pure, and it
computes the answer the simple way. **If the model is a second copy of the
production algorithm, there is no oracle**: a mutant that breaks both passes.
Write the model from the rule a caller relies on, not from the code.

## A stateful oracle

This is the shape that earns its keep, because it reaches states no
hand-written test does. The outbox is the example: its law is that replaying a
queue twice observes the same state as replaying it once.

```go
func TestOutboxReplayOracle(t *testing.T) {
	// Outside rapid.Check on purpose. Check runs the closure once per
	// generated case, so a counter declared inside it would reset 100 times
	// and tell you nothing about the campaign.
	reached := map[string]int{}

	rapid.Check(t, func(t *rapid.T) {
		db := oracleDB(t)          // one connection, see the traps below
		box := outbox.New(db)      // production
		model := newOutboxModel()  // the model: a plain struct

		t.Repeat(map[string]func(*rapid.T){
			"queue": func(t *rapid.T) {
				op := drawOperation(t)
				if err := box.Queue(op); err != nil {
					t.Fatalf("queueing a legal operation failed: %v", err)
				}
				model.Queue(op)
			},
			"replay": func(t *rapid.T) {
				if model.Pending() == 0 {
					t.Skip("nothing queued")
				}
				reached["replay with work"]++
				if err := box.Replay(); err != nil {
					t.Fatalf("replay failed: %v", err)
				}
				model.Replay()
			},
			"replay twice": func(t *rapid.T) {
				if model.Pending() == 0 {
					t.Skip("nothing queued")
				}
				reached["double replay"]++
				before := box.Replay()
				after := box.Replay() // the law: the second one changes nothing
				if before != nil || after != nil {
					t.Fatalf("replay errored: %v then %v", before, after)
				}
				model.Replay()
			},
			"": func(t *rapid.T) {
				// The checkpoint check. Rapid runs this after every action.
				got := observe(t, db)
				if want := model.Observe(); got != want {
					t.Fatalf("state diverged: %+v, model says %+v", got, want)
				}
			},
		})
	})

	// Reach, after the campaign: a law about double replay that never
	// replayed twice passed on nothing at all.
	for _, state := range []string{"replay with work", "double replay"} {
		if reached[state] == 0 {
			t.Errorf("reach: no history entered %q, so no law about it was checked", state)
		}
	}
}
```

Four things to notice, because each is a rule rather than a style:

- **The model is a plain struct with its own `Queue`, `Replay` and `Observe`.**
  It keeps no production value and reads nothing from the driver.
- **`observe` returns only data**: primitives, slices, maps, strings. Not a
  GORM model, not a `time.Time`, not anything with a pointer identity, because
  a comparison of those compares the wrong thing.
- **`t.Skip` guards an action whose legality depends on live state.** Upstream
  bans a post-generation filter and puts legality in the grammar. Rapid has no
  way to express "only draw replay when something is queued", so the guard is
  the nearest honest equivalent. Keep guards to state that genuinely cannot be
  known at draw time. Anything you can generate legally, generate legally.
- **The `reached` counter is the reach requirement**, and it lives outside
  `rapid.Check`. Upstream declares each state a law needs and fails when no
  history enters it. Rapid has nothing for this, so count the states yourself
  and report the ones nothing reached. A law about double replay that never
  replayed twice is passing on nothing.

## The four things rapid does not give you

Write each one by hand. Leaving them out is the difference between an oracle
and a property test that feels thorough.

**Reach.** Above: a counter per state a law needs, checked at the end. A rare
state gets a dedicated test that constructs it directly, calling the same
model and the same driver, never a separate assertion on a literal.

**Calibration.** A deliberately wrong answer that the check must reject. There
is no framework support, so write a test that corrupts one observation and
asserts the comparison fails:

```go
func TestOutboxOracleRejectsAWrongAnswer(t *testing.T) {
	model := newOutboxModel()
	model.Queue(testOperation)
	model.Replay()

	wrong := model.Observe()
	wrong.Applied++ // the planted error

	if wrong == model.Observe() {
		t.Fatal("calibration: the check cannot tell a wrong answer from a right one")
	}
}
```

Thin as it looks, this is the test that proves the rest mean something. A check
comparing two expressions that are always equal passes every mutant, and
nothing else in the run will tell you.

**Ownership.** Upstream puts an `owns` list on each property and judges only
that code. Gremlins has no such concept: it mutates whatever files you point it
at. So ownership is expressed twice, and they have to agree: in the law block's
last line, as prose, and in the directory or file you run the gap check on. A
survivor in a file your oracle does not own is not your gap. Say which it is.

**Fixed seeds.** Upstream keeps a fixed seed beside the random campaign. In Go,
record the seed of any failure you found and keep it as its own test with
`-rapid.seed`, or better, keep the `.fail` file rapid writes, which replays the
minimised case exactly.

## Running it

Rapid is an ordinary Go test, so `go test ./...` picks it up. The flags that
matter, all verified against rapid's source, each with a `RAPID_` environment
equivalent:

| Flag | Default | Use |
|---|---|---|
| `-rapid.checks` | 100 | How many generated cases. Raise for a sweep, not to reach a state |
| `-rapid.steps` | 30 | Average actions per `t.Repeat` sequence |
| `-rapid.seed` | random | Reproduce a run |
| `-rapid.failfile` | written on failure | Replay a minimised failure |
| `-rapid.shrinktime` | 30s | Cap on minimisation |
| `-rapid.v` | off | Show the generated values |

On failure, rapid minimises the case automatically, with no code from you, and
writes it to `testdata/rapid/<TestName>/<TestName>-<timestamp>-<pid>.fail`. The
failure message prints the exact flag to replay it. Commit that file when it
records a real bug: it is the history that reaches it.

**Never raise `-rapid.checks` to reach a state.** If a law needs a state, build
a history that enters it. More random runs is a slower way of being lucky.

## The gap check

Green is not done. Run the gap check on the code the oracle owns:

```sh
gremlins unleash ./internal/outbox/
```

Check `gremlins unleash --help` on the build you actually have before using a
flag from its README. `--test-selection`, which the README advertises, is
absent from the `dev` build that `go install @latest` produces, and a flag the
binary does not know is a hard error rather than a warning.

Its verdicts, and what each one means for you:

| Verdict | Meaning | What to do |
|---|---|---|
| `KILLED` | A test noticed the change | Nothing |
| `LIVED` | **A gap.** No test noticed | Ask why the oracle missed it |
| `NOT COVERED` | No test reaches the line at all | A missing history, usually |
| `NOT VIABLE` | The change does not compile | Nothing |
| `TIMED OUT` | The change made the tests hang | Treat as killed, but see why |
| `SKIPPED` | A `//nomutant:` directive suppressed it | Check the reason still holds |

For every `LIVED`, in this order: the histories never reach the case, or the
check does not look at that result. Widen one of them under the laws already
approved, and rerun on unchanged code.

- The oracle now fails: it found a bug. Present it as a class, confirm, fix.
- Closing it needs a rule no approved law states: that is a design question.
  Take it to the developer.
- No input can make the change behave differently, because another condition
  already decides the result: the code is redundant. Simplify production and
  name the lines you removed. Do not call the mutant equivalent, and do not
  weaken the oracle to make it go away.

Suppress only with a reason, and only for genuinely unreachable defensive code:

```go
if db == nil { //nomutant:all unreachable: the caller is the only constructor
	return ErrNoDatabase
}
```

The colon form matters. `gofmt` rewrites a bare `//nomutant` to `// nomutant`,
which suppresses nothing, and Gremlins warns rather than failing.

**Run it per directory, never on the whole module.** Gremlins reruns the tests
once per mutant, so the cost is the package's test time multiplied by the
mutant count. In this framework `internal/scaffold` alone takes minutes for one
run, which makes a whole-module sweep hours of nothing. Point it at the package
the oracle owns, and use `--diff` to limit a run to what a change touched.

**A directory is not narrow enough, and narrowing it is the part that goes
wrong.** `internal/generate` produces 5704 mutants while an oracle over the
naming owns 28 of them, so the scope has to come down to the files the laws
cover. Gremlins has no "only these files" flag, only `-E` to exclude, and
**`-E` silently ignores any regexp containing a character class**: a run with
`-E '[a-z]+_factory\.go'` reported all 5704 mutants as though the exclusion had
been accepted. Plain substrings work. Generate one `-E` per file you do not
own, then **confirm the mutant count with `--dry-run` before you trust a
verdict**, because a scope that quietly failed produces a plausible-looking
report about code the oracle never claimed.

**Do not edit the repository while a run is gathering coverage.** Gremlins
compares the module before and after the test run, and an edit of yours looks
like a test writing into the module, so it drops to one mutant at a time and
the run takes twenty minutes instead of two. Launch it, then work somewhere
else until it finishes.

A `.gremlins.yaml` at the module root holds the settings, with `--config` to
override it. Keep the mutator list and the excluded files there rather than in
a long command nobody can remember.

## Traps in a Grit backend

Each of these produces an oracle that passes while proving nothing.

**A `:memory:` SQLite database is per connection.** Every connection opens its
own empty database. A driver running a sequence across a pool sees a different
database on each call and the model agrees with none of them. One connection:

```go
sqlDB, err := db.DB()
if err != nil {
	t.Fatalf("could not reach the pool: %v", err)
}
sqlDB.SetMaxOpenConns(1)
```

**The test schema is not the production schema.** The testkit calls
`AutoMigrate`; `grit migrate` does more. A law about a constraint, a unique
index, a default or a generated column has to run against the schema
`grit migrate` produces, on Postgres. A green in-memory run is no evidence the
constraint exists.

**Replaying through your own router inside a transaction deadlocks on SQLite.**
The replay holds the only connection, and the handler it calls wants one too.
Drive the service directly, or commit before replaying.

**Never wait on the wall clock.** Load on the machine must not change a result.
Inject the clock and advance it. A `time.Sleep` in a driver makes a flake that
looks like a bug and a bug that looks like a flake.

**Hash and precision.** A value that goes through the database comes back with
the column's precision, so a chain hashed from in-memory values verifies in the
test and fails in production. Normalise what you hash to what the column
stores, and verify a chain on Postgres.

**GORM writes what you did not ask for.** A `BeforeUpdate` hook's `SetColumn`
is lost to `Save(&struct)` and honoured by `Updates(map)`. If a law is about a
field a hook sets, the driver has to use the write path production uses.

**`omitempty` on a slice sends no key at all when empty**, so a law about a
round trip through JSON has to include the empty case, and the TypeScript side
has to survive a missing key rather than an empty array.

## The checklist

Before you say an oracle is done. The `ORC` ids are the requirements in
`oracle-method.md`, and six of them are enforced by the TypeScript API and by
nothing at all in Go, so they are the ones to read twice:

- [ ] The law block reads as prose, and a reader could predict one observation
      of each law without reading production. (`ORC-003`)
- [ ] Every law quotes its authority at `file:line`, or records the developer's
      decision with their name, GitHub login and the date. (`ORC-001`)
- [ ] No law restates the code. A model of it would catch nothing.
- [ ] The model is pure, imports no production code, and is not a second copy
      of the algorithm. (`ORC-002`, and nothing in Go enforces it)
- [ ] The driver observes only data, and observes what a caller sees.
      (`ORC-005`)
- [ ] The check is the `""` action, and it is the only place a violation is
      reported. (`ORC-003`)
- [ ] Every state a law needs is counted, outside `rapid.Check`, and the run
      says so if one was never reached. (`ORC-015`, enforced upstream, yours
      here)
- [ ] At least one calibration, and it fails when the check is correct.
      (`ORC-006`)
- [ ] No ordinary unit test in the oracle file, and no fixed expected answer.
      (`ORC-016`, and `go test` will happily run one)
- [ ] If the oracle drives SQLite and the claim is about Postgres, that premise
      is named, with a Postgres witness or a stated limit. (`ORC-014`)
- [ ] The gap check has run on the owned package, and every `LIVED` is closed,
      a design question, or named as another oracle's.
- [ ] A bug found became a failing law on unchanged code **before** production
      changed, and both runs are in the finding block.
- [ ] The `.fail` file for a real bug is committed.
- [ ] The finding is in `.grit/oracle-findings.md` with an owner and a status.
