# The UI skill registry

179 design skills are installed on this machine. This file is the index, so no
Grit skill has to carry their content and no agent has to guess a name.

**Read it as a lookup, not as reading.** Find the row for the job in front of
you, invoke that skill, and come back. Nothing here is a Grit rule: these are
other people's skills, with their own opinions, and where one disagrees with
`DESIGN.md` or the project's tokens, the project wins.

Installed under `~/.agents/skills/`, symlinked into `~/.claude/skills/`.
Install or update them with `npx skills add <repo>`.

---

## The first three to reach for

Most jobs are one of these, and they are the ones worth knowing by name.

| Skill | What it is | When |
|---|---|---|
| `design-taste-frontend` | The anti-slop builder, `figma.com` and `x.ai` as the stated bar. Nine house rules, and a **finish gate that renders the page in a real browser at 1440, 1024, 768 and 390** before it will call the work done | Building or rescuing a landing page, a company site, a product page. The single strongest thing installed |
| `better-interface` | One ranked report across accessibility, layout, writing, typography, colour, polish and motion | Reviewing a screen or a whole flow, when you want one list rather than seven |
| `emil-design-eng` | Design-engineering judgement on the invisible details: press and hover states, popover origin, tooltip timing, transitions versus keyframes, drag | Polishing a component, when no narrower skill fits |

**`design-taste-frontend` installs a `Stop` hook.** It runs `gate.mjs` on every
agent stop, and does nothing unless the project has a `.taste-skill/build.json`,
so it is inert in a project that never used it. Worth knowing before it
surprises you in an unrelated repo.

---

## By the job in front of you

### Deciding how it should look, before anything is built

| The job | Skill |
|---|---|
| Pick a direction: styles, palettes, font pairings, product patterns | `ui-ux-pro-max` |
| Turn one chosen reference into measured code: palette, fonts, type scale, elements, as a live canvas | `extract-taste`, and read the token rule in `grit-ui-taste` |
| Build the page to a taste standard and have it checked | `design-taste-frontend` |
| Reach for a classic, high-end visual register | `high-end-visual-design` |
| Aesthetic direction when the job is deciding how it should feel | `frontend-design` |
| Lock a brand's look from its live site and check new code against it | `design-drift` (paid, from `ihlamury/design-skills`) |
| Harvest references in bulk | `dribbble-reference-harvester` |
| Learn the vocabulary for a look you can see but cannot name | `learn-taste`, `animation-vocabulary` |

### Building the surface

| The job | Skill |
|---|---|
| Build from a Figma file or a design image, using the project's own tokens | `build-design` |
| Choose a UI library for a new surface | `pick-ui-library` |
| Try a few variants of one component | `variant` |
| Throw together a prototype to feel an interaction | `prototype` |
| A faux product shot, or an animated demo with a cursor | `stageshow` |
| Effects: glowing borders, AI thinking states, voice visualisers, liquid metal, gooey blobs | `libraries-dev` |
| Make a UI look like an agent is generating it | `transitions-ui-generation` |

### The seven craft dimensions

Each of these is one dimension done properly, and each will also review what
exists. Use the narrow one when you know what is wrong; use `better-interface`
when you do not.

| Dimension | Skill |
|---|---|
| Type scale, spacing, font features, wrapping, truncation, punctuation | `better-typography` |
| Palettes, semantic token names, format conversion, measured contrast | `better-colors` |
| Grouping, alignment, reading order, responsive structure, room for translation | `better-layout` |
| Radii, optical alignment, shadows, icon states | `better-ui` |
| Labels, errors, empty states, confirmations, voice | `better-writing` |
| Keyboard and focus, ARIA, accessible names, announcements, zoom, WCAG 2.2 | `better-accessibility`, `accessibility` |
| What should animate, with exact values | `better-motion` |

### Motion, in the order the decisions actually come

| The job | Skill |
|---|---|
| Build one animation from scratch, deciding in the right order | `animate` |
| Coordinate several things moving together: stagger, crossfade, hero entrance | `choreograph` |
| Ready-made CSS transitions for ~40 named patterns | `transitions-dev` |
| Tune what already animates against a motion-token scale | `transitions-polish` |
| Drag, swipe, sheets, pull-to-refresh, hold-to-confirm | `gestures` |
| It is janky, choppy, drops frames | `animation-performance` |
| Find places that should animate and reject the ones that should not | `find-animation-opportunities` |
| Too much motion; make it feel faster by subtracting | `remove-animations` |
| Audit a whole codebase's motion and plan the fixes | `improve-animations` |
| Critique the motion in a diff | `review-animations` |
| Timelines and scroll-driven animation | `gsap-core` |
| React Native and Expo motion, gestures, haptics | `animate-expo` |

### Making it survive contact with reality

| The job | Skill |
|---|---|
| Feed a component worst-case data and report everything that broke | `break-ui`, `break` |
| Find and fix every layout shift, with before and after video | `fix-layout-shift` |
| Make a web app feel installed rather than browsed on a phone | `mobile-native` |
| Review built UI against the interface guidelines | `web-design-guidelines` |
| A real WCAG pass on a running page | `accessibility` |
| Model the states a component can actually be in | `state-machine` |
| Explain an interface you have inherited | `explain-interface` |
| Drive a browser: click, fill, screenshot | `agent-browser` |
| Toasts, specifically | `ask-sonner` |
| Apple's physical motion and materials, for the web | `apple-design` |

---

## The 87 brand systems

One skill per company, each a set of hard constraints pulled from that
company's real interface: spacing, radii, type, colour, density. They are a
**lookup**, not eighty-seven decisions.

Invoke as `<name>-ui-skills`, for example `linear-ui-skills`.

**How to use one.** Take the structure, the density and the restraint. Leave
the colours, the fonts and the brand. A Grit project wears its own identity,
never a competitor's, which is the same rule the scaffolded app follows.
Borrowing a known product's chrome to look established is the marketing
version of faking a logo.

**Dark mode** (26), the shelf for an operator tool or a developer product:

`ashby` `codeium` `convex` `descript` `framer` `ghost` `github` `gumroad`
`hugging-face` `launchdarkly` `linear` `liveblocks` `matter` `n26` `neon`
`obsidian` `plaid` `planetscale` `posthog` `railway` `resend` `rippling`
`robinhood` `spotify` `supabase` `webflow`

**Light mode** (61):

`airbnb` `airtable` `amplitude` `anthropic` `apple` `arc` `awwwards` `bear`
`beehiiv` `brex` `cal` `clerk` `coda` `convertkit` `copy-ai` `craft` `deel`
`discord` `dribbble` `figma` `front` `gusto` `intercom` `jasper` `lattice`
`lemonsqueezy` `loom` `loops` `mailchimp` `mem` `mercury` `miro` `mixpanel`
`mobbin` `monzo` `notion` `openai` `paddle` `pinterest` `pitch` `ramp`
`raycast` `readwise` `replit` `retool` `segment` `shopify` `shortcut` `slack`
`stripe` `substack` `superhuman` `things` `ticktick` `tldraw` `todoist`
`upstash` `vercel` `warp` `weights-biases` `wise`

### Which one, for which Grit surface

Not a rule, a starting point, and the reason each is here:

| Surface | Start from | Why |
|---|---|---|
| The admin panel, dark | `linear` `vercel` `railway` `planetscale` | Dense operator tools that stay calm at high row counts |
| A customer dashboard | `stripe` `mercury` `ramp` `retool` | Figures and tables that read as trustworthy |
| A landing page | `figma` `vercel` `stripe` `openai` | Restraint, and a product shot carrying the page |
| Auth screens | `clerk` `stripe` `notion` | A single centred card, done to death and done well |
| A command surface | `raycast` `arc` `superhuman` | Keyboard-first, fast, nothing decorative |
| Pricing | `stripe` `paddle` `lemonsqueezy` | Three tiers without looking like three tiers |
| Something with real craft to steal | `apple` `things` `craft` `bear` | Optical alignment and typographic care |
| A deliberately showy marketing page | `awwwards` | Only when the brief asks for it |

---

## What is not a design skill

Installed by the same packages, listed so nobody hunts for them:
`write-swift`, `afk`, `upskill`, `grill-me`, and the `yt-*`, `seo*` and
`golang-*` families. Ignore them here.
