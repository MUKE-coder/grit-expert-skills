# The oracle method

`grit-oracle` reads this when it builds, changes or reviews an oracle. It is
the normative part: the vocabulary, and the sixteen requirements an oracle has
to meet.

**Where it comes from.** The method is `@tanstack/oracles`, MIT, copyright
Tanner Linsley, with the skills and this checklist written by Kyle Mathews.
Upstream ships a TypeScript toolkit and five skills inside the npm package. The
requirement IDs below are upstream's, unchanged, so a citation means the same
thing in both places. What is ours is the port: upstream's obligations are
written against `oracleProperty`, a TypeScript API, and the Go half of a Grit
project has no such thing. Each requirement here therefore states the
obligation in language-neutral terms, then what enforces it in each language.

When upstream ports the toolkit to Go, this file should be deleted rather than
updated.

## One word per thing

Rotating synonyms for style is how two people end up discussing different
things. Use these, every time.

| Term | Meaning |
|---|---|
| law | A promised behaviour, stated so a reader could predict an observation without reading the production code |
| authority | Where the promise is written: a contract document and section, or a recorded decision. Production output is evidence, never authority |
| limits | What the oracle does not establish. Unresolved parts of a law go here |
| probe | A small script that calls the real public API with chosen inputs and records what happened. Every finding needs one |
| law status | `adopted` (has an authority and the developer approved it), `observed` (production does it, nobody adopted it), `open` (a question). Only an adopted law becomes an expected result |
| rival | A plausible different law that predicts a different observation for some history |
| witness | A history that shows something: that a state is reached, or that two laws differ |
| allowed set | The answers the model accepts where the contract leaves a choice open. The check accepts any member. This is how an oracle keeps an implementation's freedom |
| dynamics | How the result or state changes with each action |
| constraint | What holds in every history, whatever happens. The check tests it at every checkpoint |
| boundary condition | An edge of the domain or lifecycle: empty, zero, a limit, at capacity, cleanup. Where most defects live |
| history | Starting conditions plus a sequence of actions, including timing |
| history grammar | The values, actions and schedules that can form a legal history |
| plan | The concrete actions a history resolves to. The driver runs it; the model and check read it. It never holds expected observations |
| model | Gives the expected result of a plan without production. Pure. May read the inputs the driver recorded, never production's outputs |
| driver | Runs a plan through the real production entry point and records observations. Returns nothing, so it cannot decide a verdict |
| observation | One recorded public fact. It must be data |
| trace | The ordered observations of one history |
| checkpoint | The exact point where the contract owes an observation |
| check | Compares the trace with the model and reports a violation. **Only the check can fail a law** |
| calibration | A named wrong answer, and the law that must reject it |
| campaign | One run of a generated property: a fixed-seed run, or the random one |
| shrinking | Reducing a failing history while it still fails the same way |
| reach | The declared states that a history actually entered |
| declared state | A state a law depends on. A constructed history must enter it |
| measured state | A state the run counts but does not require |
| constructed history | A history built so that it enters a named declared state. Only these make reach required |
| fixed history | A named history, such as a regression. It is not reach |
| owns | The production files or functions an oracle answers for. The gap check judges owned code only |
| mutant | A small deliberate change to owned production code. Every mutant is wrong, so never qualify the word |
| kill | A mutant that a law rejects |
| survivor | A mutant no law rejects. Every survivor is a gap |
| gap | Owned behaviour the oracles do not judge. It closes when a law kills it, or the code is removed |
| dead code | Code whose removal no legal history can observe. Remove it |
| RED | The extended oracle failing on unchanged production. It shows the oracle can see the defect |
| GREEN | The same oracle passing after the change |

**There is no such thing as an equivalent mutant, and no such thing as an
unobservable effect.** A survivor shows a missing history, a missing
observation, a missing law, or dead code. An effect no check sees is an effect
the driver does not record.

## Naming in the model

For every model state, action and observation, one of these:

1. It represents a production concept: use the production term.
2. It combines production concepts: name the abstraction and list what it
   combines.
3. It splits one production concept: qualify each part and state the split.
4. It exists only in the model: say so, and do not give it a production name.

Aligned names are not copied logic. A model must not borrow production's
queues, caches or helpers just to share their names.

## How to read a requirement

`MUST` is required when its trigger applies. `SHOULD` is expected unless there
is an explicit, technically grounded reason. `MAY` is optional. Only the
uppercase words create an obligation.

Score the obligation, not the presence of a heading or a comment template.

**There are no exits.** No requirement is met by declaring something out of
reach. The only code excluded from the gap check is probe-only code. A gap
nobody can kill or remove is a tooling bug: stop, and report it with its key
and the evidence. You never decide that a mutant is invalid.

---

## ORC-001: Authority and limits

- **Trigger:** A test computes or constrains an expected result.
- **Obligation:** The oracle MUST name the law, its authority, and the limits
  of what it establishes.
- **Go:** The law block comment carries all three. There is no field to
  enforce it, so a review checks it.
- **TypeScript:** `law.statement`, `law.authority` and `law.limits` are
  required fields of `oracleProperty`.
- **Evidence:** A reviewer can trace the expected result to a contract document
  and section, or to a decision with a name, a GitHub login and a date, and can
  say what the oracle does not establish.

## ORC-002: Independent judgment

- **Trigger:** An oracle compares production with an expected result.
- **Obligation:** The expected result MUST be derived independently of the
  production machinery it judges.
- **Both languages:** Not enforced by anything. A review checks it, and it is
  the requirement most often broken by accident.
- **Evidence:** The model does not import or reproduce the production
  classifier, transition, comparator or state machine it judges. In Go that
  means the model lives in the test package and imports nothing from the
  package under test except its types.
- **Not required:** Independence of the driver. The driver is supposed to call
  the real thing.

## ORC-003: The oracle is a literate program

- **Trigger:** Any oracle.
- **Obligation:** Opening prose MUST state the law and its limits before any
  mechanics. Prose beside the model MUST say why its independent rule predicts
  the promised result. The contract, grammar, model, driver and check MUST stay
  distinguishable. A change to the executable law MUST update its prose in the
  same change.
- **Go:** The file's opening doc comment is the law block. Keep the model,
  the generators, the driver and the check as separate named functions, so
  "distinguishable" is structural rather than a promise.
- **TypeScript:** `oracleProperty` takes them as separate options.
- **Does not satisfy:** Code alone, headings with no explanation, or an
  explanation that exists only in a pull request.

## ORC-004: Grammar controls

- **Trigger:** A property claims coverage of a legal input or history grammar.
- **Obligation:** The change MUST account for four things:
  - **Reconstruction:** every known valid example can be generated.
  - **Ablation:** each axis or rule has a stated contribution.
  - **Range:** the bounded domains and marginal cases are stated.
  - **Exclusion:** a nearby invalid history is named, and the grammar rejects
    it.
- **Contract change:** Narrowing the grammar, a filter or a validity predicate
  removes histories from the claim. It MUST say which previously legal
  histories it removes, and why.
- **Go:** Legality belongs in the generator. `rapid`'s `.Filter` discards after
  the fact and biases the campaign, so prefer generating only legal values. A
  guard that depends on live state is the one honest exception.
- **TypeScript:** Legality belongs in the arbitrary and `resolve`, never in a
  filter afterwards. `fc.pre` in an oracle file is a finding.

## ORC-005: Production path and observation

- **Trigger:** Any oracle used as evidence about the product.
- **Obligation:** The driver MUST exercise the named production entry point
  and MUST record the promised public observation at the named checkpoint.
- **Both languages:** Observations MUST be data. In Go that means primitives,
  strings, slices and maps, never a GORM model, a `time.Time`, a channel or
  anything with pointer identity, because comparing those compares the wrong
  thing. Convert first.
- **Information sufficiency:** If a law says a result is owed at a checkpoint
  before production has the facts it needs, the evidence MUST show whether
  those facts arrive by then. A green comparison after later delivery is not
  proof of the earlier result.
- **Not required:** Observing internal facts the contract does not expose.

## ORC-006: Calibration

- **Trigger:** Any important generated property, or a claimed oracle repair.
- **Obligation:** The evidence MUST name at least one plausible wrong answer
  and show that the relevant law rejects it.
- **Go:** Nothing enforces this. Write a test that corrupts one observation,
  or swaps in a deliberately wrong model, and asserts the comparison fails.
- **TypeScript:** A `calibration` names the wrong answer and the law that must
  reject it, and the calibration test fails if that law does not report it.
- **Evidence:** The wrong answer reaches the intended checkpoint, and the law
  reports the distinguishing failure.
- **Why it is the requirement to skip last:** a check comparing two
  expressions that are always equal passes every mutant, and nothing else in
  the run will tell you.

## ORC-007: Fixed and random campaigns, with direct replay

- **Trigger:** Any important generated property.
- **Obligation:** The same property, generators, driver, check and budget MUST
  run with a fixed seed and without one, and a failure MUST be replayable
  directly.
- **Go:** `rapid` prints the exact flag to replay a failure and writes a
  `.fail` file under `testdata/rapid/`. Commit that file when it records a real
  bug. Keep a fixed seed as its own test for a failure you have found.
- **TypeScript:** Enforced. A raw `fc.assert`, `fc.check` or `.prop` in an
  oracle file is a way around it, and the lint rule reports it.

## ORC-008: Stateful models stay minimal

- **Trigger:** A change adds, removes, combines or splits state in a stateful
  model.
- **Obligation:** The change MUST say whether a legal continuation of one or
  more actions can distinguish two states the model proposes to treat as
  equal, by a later observation or by which actions become legal.
- **Evidence:** A distinguishing history justifies state that is kept. Removed
  state needs an argument that it cannot change a promised observation or an
  action's legality.
- **The example worth remembering:** a queue holding `[1, 2]` and one holding
  `[1, 3]` agree after one dequeue and differ after two. One action is not
  enough to judge a model's state.

## ORC-009: Vocabulary mapping

- **Trigger:** A model combines or splits production concepts, or introduces a
  model-only term that could be mistaken for a production one.
- **Obligation:** Map the differing concepts explicitly. Use the project's term
  for a shared domain concept and this file's term for an oracle concept.
- **In a Grit project** the project's terms are in `TERMINOLOGY.md`, and a
  finding that two things share one word is itself worth logging.

## ORC-010: Failure fidelity and cleanup

- **Trigger:** Shrinking, capture or cleanup can replace or erase a failure.
- **Obligation:** The original violated law and checkpoint MUST survive, and
  the driver MUST release what it created.
- **Go:** `rapid` minimises automatically and keeps the first failure. Use
  `t.Cleanup` for anything the driver opened. A driver that leaks a database
  handle across a hundred campaigns fails for reasons that have nothing to do
  with the law.

## ORC-011: An independent second formulation

- **Trigger:** A reviewer names a plausible fault that production and the model
  could share, and a different formulation could tell them apart.
- **Obligation:** The change SHOULD add that formulation. If it does not, the
  evidence MUST say why it is impractical, and the risk goes in the limits.
- **Does not satisfy:** Agreement between two structurally identical paths.
  Two copies of the same mistake agree perfectly.

## ORC-012: Review evidence

- **Trigger:** A change claims an oracle is new, repaired, or fully audited.
- **Obligation:** The evidence MUST record the outcome of every applicable
  requirement, and MUST name the ones that do not apply, each with a reason
  tied to its trigger.
- **Bug-class closure:** A claim that a change eliminates a class of bugs MUST
  name the contract, the history, the production path and the observation
  boundary, plus a wrong design rejected at the checkpoint. A known reachable
  counterexample prevents the claim.
- **In this pack** the versioned record is `.grit/oracle-findings.md`, in the
  repository, tied to the commit. An editable issue body is not enough.

## ORC-013: A distinguishing witness for a boundary law

- **Trigger:** An oracle is cited as protecting a conditional, threshold or
  range law beyond its named examples.
- **Obligation:** The evidence MUST show a legal witness that reaches the law's
  premise, and a nearby in-domain witness whose observation distinguishes the
  law from a plausible wrong boundary. Otherwise the claim MUST be limited to
  the tested cases, and the gap stated in the limits.
- **The trap:** for a numeric threshold, cases on opposite sides are not
  enough if a misplaced threshold still produces every expected result.

## ORC-014: Controlled-premise handoff

- **Trigger:** A stub, a fake or a controlled host supplies a premise that
  matters to the result, and the result is cited as evidence about the real
  thing.
- **Obligation:** Identify that premise, and either point to a witness where
  the real provider supplies it, or state the cross-boundary claim as
  unresolved in the limits.
- **In a Grit project this is the one that bites.** An oracle driving SQLite
  in memory and cited as evidence about Postgres is exactly this trigger. The
  premise is the schema and the type behaviour, and the receiving witness is
  the same oracle with a Postgres driver.

## ORC-015: Declared reach

- **Trigger:** A change adds or changes a generated property, its histories or
  its driver, or cites one as evidence for a repair.
- **Obligation:** The property MUST declare the states its laws depend on, and
  a history MUST be constructed to enter each one.
- **Go:** Nothing enforces this. Count the states in a map declared outside
  the campaign, and report any that nothing entered. A literal example is not
  reach, and a regression history is not reach.
- **TypeScript:** Enforced. Every state in `states` must be named by a
  constructed history, and a run where one is not entered fails.
- **A law that needs a state N times needs N constructed histories.** Raising
  the run count to reach a state is a slower way of being lucky.

## ORC-016: Oracle files hold laws only

- **Trigger:** A file defines an oracle, its histories, or a campaign.
- **Obligation:** The file MUST NOT contain ordinary example-based unit tests
  or standalone concrete assertions. A fixed regression MUST go through the
  same model, driver and check as the campaign, and MUST NOT state its own
  expected answer.
- **Go:** Keep oracles in `*_oracle_test.go` and ordinary tests in
  `*_test.go`. A `TestFoo` asserting `got == "bar"` inside an oracle file is
  the thing this forbids, and in Go nothing will stop you.
- **Does not satisfy:** Renaming a unit test, adding contract prose, or
  wrapping a fixed expectation in a property runner.

---

## Two red runs that are not bugs

ORC-001 and ORC-002 each have a failure mode that presents as a production bug
and is not. Both happened on this method's first use in this repository, and
both cost more than the bug they were chasing.

**The law is stated at a level where it cannot hold.** The first law was "for
every pair of distinct resource names, their plurals differ", owned by the
generator's name builder. It was red, the pluralizer was fixed, and it stayed
red, because `calf` and `calve` have one plural in English and no code change
can give them two. The law was unsatisfiable, which means it was never a law.

The test for this before you write it: name the thing that would have to be
true of the world, not of the code. If the world does not supply it, the law
belongs one level up, on whatever is allowed to refuse. The plural law moved
onto the generator's refusal, where it holds, and the impossible version was
written down as a limit and a test of its own, so nobody states it again.

**The model is wrong, not production.** On a red run the model is the first
suspect, not the second. The plural oracle's first failure was
`"Aacalfve" after "Aacalf" was allowed`, which reads as a missed collision. It
was not: the model built its colliding pair by appending `ve` to a `-ves` stem,
giving `calfve`, which shares a plural with nothing. Production was right to
allow it.

A model that constructs an input is making a claim about the domain, and that
claim is as likely to be wrong as the code. Before reporting a finding, derive
the smallest failing case by hand and check that it really is an instance of
the class the law describes. ORC-002 keeps the model from copying production;
it does not make the model correct.

## Choosing a model

Use the first style that can state the law.

1. **The observation is a function of the inputs or the whole history.** A
   pure function from the plan to the expected observation. The default.
2. **A data structure with a simple abstract view.** A naive reference
   structure: a slice, a map, a sorted copy. Compare production's observable
   state with it at each checkpoint.
3. **A lifecycle or protocol with named phases.** A transition table of
   `from, event, guard, to, effect`.
4. **A stateful API with no natural phases.** A pure step function,
   `(state, action) -> (state, expected)`, defined for every legal action.
5. **The exact output is hard to compute.** State relations between runs
   instead: a round trip, incremental equals recompute, order independence.
   Each relation needs a calibration that shows it can fail.
6. **The contract allows several outcomes.** Predict the allowed set, and cite
   the clause for each choice. Never pick one outcome the contract leaves
   open.

Mixing styles is fine. When two fit, draft both briefly, keep the one that
states the law most directly, and name the other in the limits.

## Patterns that are findings on sight

| Pattern | Why |
|---|---|
| An expected value captured from production output | The model now agrees with the bug |
| A model that imports the production code it judges | ORC-002, and it will agree with every mutant |
| The same expression on both sides of a comparison | The check cannot fail |
| A check whose only assertion is "did not panic" or "not nil" | Stands in for a law nobody wrote. Allowed only when that IS the adopted law, and then it needs its own calibration |
| A model that branches on a case name or a literal id from the grammar | It is reading the answer off the question |
| Narrowing the generator until a failure goes away | The failure was the point |
| Pinning the one input that failed | A regression, presented as a law |
| Changing production before the oracle is red | The fix is then unproven, whatever the test says afterwards |

The last three are the common shortcuts, and all three feel like progress.
