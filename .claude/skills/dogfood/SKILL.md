---
name: dogfood
description: Check how SkipHow actually behaved in a real session, using the owner's own transcripts. Use when asked why a run misbehaved, whether a plugin version works, where the time or tokens went, or to turn something observed in real use into a change to the shipped skill, weighed against how comparable projects solve it. For developing SkipHow in this repository only.
---

# Dogfood

SkipHow changes from what goes wrong in real use, not from redesign. This skill looks at a real session and
works out what the package told the run to do, what the run actually did, and whether the evidence supports
blaming the package.

It is a contributor tool and does not ship. Do not invoke the `skiphow` skill to do this work: the package
here is the thing under test, not the authority.

## Find the session

The owner normally pastes a piece of text from the session they mean. Search the transcripts for that text and
work from the file it appears in.

Transcripts are JSONL, one file per session, under the host's own projects directory in the user's home. A
session's subagents are separate files beside it. Inspect the current record shape before relying on it:
field names and layout change between host versions, so read what is actually there rather than assuming last
month's structure.

Ordinary search plus a few lines of Python is the whole toolchain. Finding the session is one `grep`; reading
it, and adding up time and tokens per subagent, is a short script written on the spot. Do not build a standing
tool for this. One existed, grew to thousands of lines defending against tampering with the owner's own local
transcripts, and answered the question worse than a `grep` does.

Transcripts hold other projects' private work. Treat everything in them as confidential, keep session content
out of delegate briefs and any external output, and check anything before copying it into a durable file.

## Read the session

Aim at whatever the question is about. Usually some of:

- **Which package version ran**, and what its text said at the time. Compare against that version from git
  history, never against the current tree.
- **What reached the agent's context.** This one inverts conclusions when you get it wrong, in both
  directions. A file path appearing in a command is not proof the file's text reached the agent, and searching
  a file puts matching lines in context rather than the rule. The other direction is easier to miss: a path
  pattern under-counts, because `cd .../references && cat tracked-work.md` never contains the string
  `references/tracked-work.md`. Search for the file's own opening sentence instead. A path-based scan once
  reported zero loads where there were several, and the wrong number was already in front of the owner before
  it was caught.
- **What the owner actually asked**, in their own words. Owner input arrives through more than one channel, so
  do not read only the obvious one or you will miss turns, including the moment permission widened.
- **What it cost.** Elapsed time, tokens, and how much of both went to subagents. Transcripts carry per-message
  usage and timestamps; that is where "slow" and "expensive" become specific.
- **What it did, and what it reported**, and whether those two agree.

## Judge it

Say which of these the evidence supports, and say `UNVERIFIED` when it supports none of them. That is the
honest default, not a failure.

- The package's own wording caused it: missing, ambiguous, contradictory, or never reachable. One session can
  show this, because it is a readable property of the text.
- The wording was plain and in context, and the run deviated anyway. One session never shows this.
- The expectation was wrong: the package deliberately leaves this to judgment, or something in the project
  narrowed it.

Count honestly and in whole sessions, and pool only sessions where the same text governed. Two deviations in
one session are one observation. A finding the run noticed and silently dropped leaves no trace, so anything
that looks like conformance is an upper bound.

## Name a cause only from the text

A pattern across installed sessions is an observation, not a cause. Proving which sentence produced it takes
isolated paid runs, and the owner runs no paid model sessions for this repository: start none and propose none.
Name a cause when the text itself shows it, as missing, ambiguous, contradictory, or unreachable wording.
Otherwise the cause stays `UNVERIFIED`. A field failure seen in eighteen long sessions once loaded fine in every
isolated run of the same package, which located the cause in what those sessions carried and not in the
wording that was about to be changed. Weigh a proposed fix against that possibility.

## Design the fix

Only when the evidence names a defect in the package's own wording. A verdict of `UNVERIFIED`, a run that
deviated from text that was plain and in context, and a question that was only ever about cost or time all end
at the report. Do not manufacture a change for them.

Identify the shared failure mechanism behind the example, separating it from incidental symptoms. Choose
the solution that reliably fixes the whole supported class of problems at the lowest total cost under the
owner-outcome contract. A smaller change that leaves part of the class open is not cheaper, because the next
run pays for it. Its acceptance should cover materially different manifestations and preserve
legitimate behavior that only resembles the symptom. Generalize only as far as the evidence and the owner's
requested outcome justify.

SkipHow runs on frontier models. Write prompts and instructions around outcomes, authority, constraints, and
observable success, leaving methods to their judgment. Prescribe steps or gates only where evidence shows
that they are needed to preserve a material outcome or boundary.

Start with this project's own record. The decision history and the prior art page say what was already
argued and turned down, so a settled argument is not reopened without new evidence. When this session is
that evidence, say so.

Those same pages name which outside projects are comparable on the shape in front of you. Read the ones that
are, as their text stands now rather than as this project summarised it or as you remember it; both go stale,
and a claim about a project that was not read is not evidence. Note what the mechanism costs the person living
with it, because that cost is usually why SkipHow left it out, and apply the adoption rule recorded there.
Finding nothing comparable, or nothing worth taking, is a normal result and is worth a sentence.

Prefer deleting a contradiction, then tightening a sentence, then moving it so it loads earlier. Adding is last,
and a rule that must hold on every request belongs in the always-loaded part rather than in a file that may
never be opened.

Then say what else it could have been. Two or three candidates that differ in how much of the class they
cover, each with the wording it changes and where it lands, whether it loads on every request or behind a
trigger the agent can evaluate without opening the file, what it costs every future run, what it borrows, and
what would show it was the wrong call. Recommend one and say why the others lose. That is how the reasoning
gets checked, not a menu to be picked from: the choice goes back to the owner only where the candidates differ
in something the kernel reserves for them.

One session can prove wording is broken. It cannot prove that agents in general need a new procedure. Resist
adding steps, gates, or ceremony on that basis, here or in the package.

## Review it

A change to the shipped instructions gets one independent review before it is finished, from a reviewer
inside the working session, never a separate Codex or Claude Code run.

Give it the branch and let it read the files itself rather than pasting a diff. Put the qualifying and
disqualifying bars from `AGENTS.md` in the brief, because without them it returns rephrasings. Ask for
where, which category, and what breaks. A later round converges only when it is told what earlier rounds
settled and what was refused, and told not to raise those again.

Confirm every finding against the file yourself before acting, and check the history rather than the current
tree: `git log -S "<the sentence>"` tells you which release a sentence entered, which is how you find out
that the run you are blaming ran on text that did not exist yet. Record what was confirmed and what was
refused, with the reason, in the release notes.

## Report

Say what you found, what the evidence supports, and what stays uncertain. Where there was a fix to design,
the candidates and the recommendation go with it. No fixed template, no required headings, no bookkeeping
about which sessions were reviewed before.

When the evidence supports a fix, carry it through implementation, verification, and a new plugin release
for users without a separate owner request. Honor explicit analysis-only, planning-only, and no-release
restrictions. Own technical decisions, follow the repository's contributor rules, and stop only at a real
product choice or an action outside the authority granted for this workflow.
