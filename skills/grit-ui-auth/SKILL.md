---
name: grit-ui-auth
description: >-
  Build and review every screen on the way in: sign-in, sign-up, forgot and
  reset password, email verification, two-factor, organisation setup and the
  invitation accept. Owns the error copy, the eight states and the rule that
  the customer's shell is not the operator's. Use for "the login page", "sign
  up", "forgot password", "the auth screens", "onboarding", "create
  organisation", "the 2FA screen", or any page somebody sees before they are
  signed in.
---

# grit-ui-auth

You build the narrowest, highest-stakes surface in the product. One card, four
fields, and every single person who ever uses the product passes through it.
A landing page that disappoints loses a visitor. An auth screen that confuses
loses a customer who had already decided to buy.

Read `../grit-references/craft-standard.md` and the button, busy-state and
inline-validation sections of `../grit-references/premium-details.md`.
`grit-ui-taste` should have set the direction first.

## The rule that is broken most often

**The customer's auth shell is not the operator's.** They are different
products for different people and they must not share a layout.

The scaffold shipped this wrong and it was embarrassing in a specific way: a
customer signing up for a client's product was given the admin console's
themed split screen and read *"The admin dashboard for your application"*. The
person buying the product was told they were configuring somebody else's
software.

So:

- `apps/web` has its **own** auth shell: a single centred card. Quiet, short,
  the project's name and nothing about administration.
- The admin console has its own, and it has **six style variants across six
  files**. A change to login or sign-up there needs six edits, and a change
  made in one file only will look fixed in development and be wrong in five of
  the eight themes.
- The admin console has **no public sign-up**. Operators are invited or
  seeded. If you find a public `/sign-up` in the panel, that is a bug.

## The anatomy of the card

One centred card, and the order inside it is not decorative:

1. The project's name or wordmark. Never Grit's.
2. One `h1` that says what this screen is for, in four words.
3. The primary method, whatever most people use.
4. Then the alternatives, visually quieter.
5. Then the one link out: forgot password on sign-in, sign-in on sign-up.

What does not belong: a feature list, a testimonial, a statistic, a cookie
banner competing with the submit button, or a second call to action. The one
action is the point, and anything beside it is a reason to leave.

`clerk`, `stripe` and `notion` are the shelf worth studying here. Auth is the
most-iterated screen in software and those three have done it to death.

## Errors, which are the whole craft

Auth is mostly error states. Getting them right is most of the work, and there
is a security constraint that makes it harder than it looks.

**Say the same thing for a wrong password and an unknown email.** "Those
details do not match an account." Distinguishing them hands an attacker a list
of who has accounts. This feels unhelpful and is not negotiable.

**A locked account answers like a wrong password**, for the same reason, and
Grit's API layer already does this. Do not add a message that undoes it.

**Validate on blur, not on keystroke.** Telling somebody their email is
invalid while they are typing the third character is the single most
irritating pattern in forms. Validate when they leave the field, clear the
error as soon as they fix it, and never move the submit button to make room
for an error message.

**Errors go beside the field they belong to**, and a form-level error goes
above the submit button, not at the top of the page where it is scrolled out
of view on a phone.

**Say what to do next.** "Password must contain a special character" is a
rule. "Add a symbol, such as ! or ?" is help.

## The states

Eight on every control: default, hover, focus-visible, active, disabled,
loading, error, success. On this surface two are load-bearing:

**Busy is not disabled.** While the sign-in is in flight, a greyed-out button
reads as "you may not sign in", which is a lie and is frightening on this
screen specifically. Keep the colour, swap the icon for a spinner, set
`aria-busy`, change the label from Sign in to Signing in.

**Success needs to be visible on the slow paths.** Sign-up, password reset and
email verification all end in "we sent you something". That screen is a real
screen, not a toast: it says which address, what to look for, and what to do
if it does not arrive. A toast that vanishes is how people end up stuck.

## The flows, not just the pages

An auth screen that is beautiful and ends nowhere is worthless. Four whole
flows, each of which has to arrive somewhere:

| Flow | Ends at |
|---|---|
| Sign up | the dashboard, or organisation setup if the project has organisations |
| Sign up with a chosen plan | billing, with the plan still chosen |
| Forgot password | signed in, not back at sign-in |
| Invitation accept | inside the organisation that invited them |

Where a new account goes is `lib/after-signup.ts`, which holds **two
injectable lists and `afterSetupPath`**, not a branch in the register page. A
plugin adds to a list. Stripe fills `afterSetupPath` with `/billing`, and the
chosen plan rides through on `?plan=`, which the edge gate keeps through its
redirect.

**The plan somebody picks has to survive the whole flow.** It died at the end
of sign-up once, and the symptom was reported four separate times as "sign-up
routes to the dashboard instead of signup", which is what a reader says when
the real cause is three layers down.

## An outage is not a sign-out

The guard on the signed-in area has two failures to tell apart, and they look
identical from inside one `if`.

**Signed out** is a 401: the session is gone, and the sign-in page is where
they should be. **Unreachable** is a 500, a timeout or a dropped connection:
the session is fine and the server is not. Sending the second case to sign in
is wrong twice over. They cannot sign in, because the API that would answer is
the one that is down. And the edge gate still holds their session marker, so
it sends them back, and the two gates volley between `/login` and
`/dashboard` until somebody closes the tab.

Grit's `useMe` encodes the distinction already: it returns `null` for a 401
and throws for everything else. Only `null` redirects. An error says the
server cannot be reached, keeps them where they are, and offers a retry that
recovers in place.

The same split applies one layer down, on every signed-in screen: a request
that failed is not a fact about the account. A dashboard with no error branch
renders "Email: Not confirmed" and "Profile: Unfinished", which are two false
statements presented as facts, each with a link inviting somebody to go and
fix something that was never broken.

## Two traps that will cost you an afternoon

**A stale browser bricks the next project.** A previous project on
`localhost:3000` leaves `grit.active_org` and a session marker behind. The new
project sends that organisation id on every request, the tenant middleware
correctly refuses it, the route guards read "signed out" while the edge gate
reads its own cookie as "signed in", and the two bounce the reader between
`/login` and `/dashboard` forever. **Check the browser's storage before you
read a single line of code**, because this looks exactly like an auth bug and
is not one.

**The marker cookie is stamped in one place.** `grit_admin_session` and
`grit_web_session` are set in the API client interceptor, not at the call
sites. Adding a sign-in path does not mean adding a cookie write.

## Non-negotiables

Real `<form>` with a real submit, so Enter works and a password manager can
see it. `autocomplete` on every field: `email`, `current-password`,
`new-password`, `one-time-code`. `type="email"` so the phone keyboard is
right. A visible focus ring on every stop. The whole flow operable from the
keyboard, because this is the one surface where a broken keyboard path locks
somebody out entirely. 44x44 targets. Contrast computed. One accent. No
horizontal scroll at 375px. No em dashes in rendered copy. The project's
identity, never Grit's.

## Before you say it works

1. **Walk every flow in a browser**, signed out, in a clean profile. Sign up,
   sign in, forget the password, reset it, accept an invitation. A screenshot
   of a form proves nothing about where it goes.
2. **Clear site data first**, or you are testing the trap above rather than
   your change.
3. **Submit each form empty, then with one field wrong**, and read the errors
   as a stranger would.
4. **Tab through, with a password manager installed.**
5. **At 375px**, where this surface is most used.
6. `break-ui` with a 200-character email, a one-letter name and non-Latin
   text.

Hand over: anything about tokens, sessions, lockout or scope to
`grit-security`, which owns those and where the copy rules above come from; a
verdict on the visual result to `grit-design-review`; the admin panel's own
screens to `grit-admin`.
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
