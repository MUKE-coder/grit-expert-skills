# Oracles in TypeScript

`grit-oracle` reads this for the TypeScript half of a Grit project:
`packages/shared`, the admin runtime, the `lib/` helpers, the data table.

This file is deliberately short, and it will stay short. The TypeScript
toolkit is `@tanstack/oracles`, and **its five skills ship inside the npm
package**, so they are installed in the project and move with the release. A
copy here would be a second version with no way to tell which is right. The
same rule `stageshow` gets: point at it, never summarise it.

What this file carries is the part that is ours: how it gets installed in a
Grit project, and what to know before the first run.

## Install

In the app that owns the code, not at the root:

```sh
pnpm add -D @tanstack/oracles@latest fast-check
```

Grit already pins `vitest ^4.1.12` in all three frontend templates, which
satisfies the peer range of `^4.1 || ^5`, so Vitest is usually already there
and already compatible. Check before adding it: a second Vitest in one
workspace is its own afternoon.

Projects pin `pnpm` to an exact version, so use the project's package manager
rather than npm. An `npm install` here leaves packages unlisted and the gap
check will tell you so in a way that looks like a different problem.

## Then read these, in the project

From `node_modules/@tanstack/oracles/skills/`:

| Skill | When |
|---|---|
| `oracles-explore/SKILL.md` | Finding where an oracle would help, and proposing one |
| `oracles-design/SKILL.md` | Writing or changing an oracle, or changing code an oracle owns |
| `oracles-review/SKILL.md` | Reviewing oracle work |
| `oracles-evaluate-review/SKILL.md` | Acting on review findings |

Read the one you need in full. They are not a summary of anything, and the
options of `oracleProperty` are typed in
`node_modules/@tanstack/oracles/src/oracle-property.ts`: read them there rather
than guessing.

`oracles-setup` also exists, and it is the one to be careful with. It wants to
write a block into `AGENTS.md` or `CLAUDE.md`, add a lint preset and configure
the gap check across the repository. In a Grit project, **do not let it write
to `CLAUDE.md`**: that file is gitignored here, so guidance in it reaches
nobody else. Put the block in `AGENTS.md`.

## What it gives you that the Go port does not

Worth knowing, because it changes how much you have to write by hand:

| Enforced upstream | In Go you write it |
|---|---|
| `law.statement`, `law.authority`, `law.limits` as required fields | Prose in the law block, checked by review |
| `states` with a constructed history per state, failing when one is not entered | A counter outside the campaign, and you report it |
| `calibration` bound to a history, failing if the named law does not reject the wrong answer | A test that corrupts an observation |
| `owns` per property, so the gap check judges only owned functions | The directory you point `gremlins` at |
| Fixed and random campaigns from one declaration | A seeded test beside the random one |
| A lint plugin: no unit tests in an oracle file, no raw `fc.assert`, a pure model | Nothing. `ORC-016` is on you |

So an oracle in the TypeScript half is cheaper to get right, and the
requirements in `oracle-method.md` are mostly already met by the API. The Go
half needs the same requirements met deliberately.

## Two things that bite in a Grit frontend

**One React, when there is an Expo app.** With `apps/expo` in the workspace,
every web frontend pins Expo's React. Adding a dependency that drags a second
React in breaks every component test at once, and the failure does not mention
React. Check the resolution before you add anything.

**An unknown Tailwind utility renders nothing and reports nothing.** Not an
oracle problem in itself, but it is why a law about a rendered surface is a bad
law: it will pass against a component that renders an invisible element. Put
laws on the data and the logic, and leave the pixels to `grit-design-review`.

## Where the oracle files go

Beside the code they own, in a `__oracles__` directory or named
`*.oracle.test.ts`, and committed. Make sure the Vitest config picks them up:
the project's own `include` may not, and the gap check prints which config it
used, so read that line on the first run.
