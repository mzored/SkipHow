# Prior art

SkipHow exists because I used the popular agent frameworks on my own work first and kept hitting the same wall. This page records what I took from each of them, what I left out, and why. It is not a benchmark. None of these projects has been run side by side with SkipHow on the same task, and nothing here claims any of them is worse at what it set out to do.

## What I tried

| Project | Mechanism kept or studied | Boundary SkipHow chose instead |
| --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Scoped re-review, worktree practice, naming the break a test would catch, checking a finding before acting on it, compact delegate returns | Adaptive method selection instead of mandatory brainstorming, design approval, planning, TDD, and review stages |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | Small methods, the question frontier, diagnosis from a feedback loop, tests through the caller's interface, the deletion test, vertical slices | No setup interview, no owner-operated spec and ticket chain, no candidate menus |
| [Paperclip](https://github.com/paperclipai/paperclip) | External task state, idempotent reconciliation, dependency semantics | No server, task database, company model, or dashboard |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Stating intent clearly for a material contract change; thin host packaging | No proposal, specification, design, and task artifacts for every change |
| [BMAD](https://github.com/bmad-code-org/bmad-method) | One governing entry; planning depth chosen from the work | No personas, menus, repeated handoffs, or standing ledgers |
| [GSD](https://github.com/open-gsd/gsd-core) | Fresh context per unit, dependency-aware parallelism, proportional depth | No large command tree, mandatory phases, or parallel state files |
| [Mesa](https://github.com/msoedov/mesa) | Atomic ownership, event-driven wake-up | No fixed roles, embedded tracker, or company simulation |
| [Autonomous PM](https://github.com/mlobo2012/autonomous-pm-plugin) | Keeping the owner's statements, proposals, and assumptions apart | No standing personas or mandatory scoring |
| [Ponytail](https://github.com/dietrichgebert/ponytail) | Sufficient reuse, concrete complexity findings, fixes checked beyond the reported path, replacements that finish their callers | Accepted behavior and total cost govern simplification; no line-count objective, mode, hook, or debt ledger |
| [Addy Osmani's agent skills](https://github.com/addyosmani/agent-skills) | Delete an abstraction before polishing it; a removal takes its tests and docs; stop when doubt stops producing information | No slash-command lifecycle |
| [claude-flow](https://github.com/ruvnet/ruflo), now Ruflo | Parallel reads are safe and parallel writes are not, so one writer per checkout | No coordination runtime |
| [Anthropic's skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Leave out what a capable model already knows; keep the skill short | A character limit per file, because compaction keeps only the first 5,000 tokens of an invoked skill |

## What went wrong for me

Every one of these got something right. The problem was consistent, and it was not quality.

They ask the person who owns the product to operate the software process. I was choosing between `/plan`, `/spec` and `/implement` before I had finished saying what I wanted. I was approving ticket granularity, spec wording and test seams for changes I could describe in one sentence. On a small fix the ceremony cost more than the fix.

Users of the closest project reported the same thing. These are user reports, not a project position: on 2026-09-04 the GitHub API gave `author_association: NONE` for all three authors, and all three issues were open.

- [Issue #962](https://github.com/mattpocock/skills/issues/962) reports enum values and architecture terms put to nontechnical users. SkipHow adopted its fix: ask about the visible outcome, then map the answer to the technical term.
- [Issue #883](https://github.com/mattpocock/skills/issues/883) reports blocking questions from setup, TDD, review and implementation that deadlock when no human is attached.
- [Issue #885](https://github.com/mattpocock/skills/issues/885) reports missing completion and escalation seams when the skills run under an external orchestrator.

So the methods were fine. The owner was the one expected to drive them.

## What SkipHow does instead

One CTO kernel stays in context on every request about the project, and the agent opens a focused playbook when the act in front of it calls for one. Playbooks are not routes, stages, commands or personas. The [owner-outcome contract](outcome-contract.md) states what the product owes.

That leaves a different division of labour. You decide what people will see, scope, priority, cost, risk, privacy and rollout. SkipHow decides libraries, schemas, tests, branches, decomposition and review. It comes back to you only for an open product choice, an action that needs your grant, work only a person can do, or a blocker outside the project.

## The primary influence, and the licence

[Matt Pocock's skills](https://github.com/mattpocock/skills) is the main influence. It showed that engineering guidance splits into small disciplines, and SkipHow keeps that modularity inside one portable owner skill without copying the package layout. The repository is MIT licensed. The adapted paths and the inspected revision are in [`SOURCES.json`](../plugins/skiphow/SOURCES.json), and the package carries the licence and copyright in [`THIRD_PARTY_NOTICES.md`](../plugins/skiphow/THIRD_PARTY_NOTICES.md). Every idea taken from the other projects is written in SkipHow's own words, with no source text or code. Outside agent tooling, the plan workflow's thin first slice comes from Hunt and Thomas's [tracer bullets](https://www.artima.com/articles/tracer-bullets-and-prototypes), and refactoring in small reviewable units from [Martin Fowler](https://martinfowler.com/bliki/OpportunisticRefactoring.html) and [Google's review practice](https://google.github.io/eng-practices/review/developer/small-cls.html).

Two adopted ideas were later removed. The `wayfinder` claim, where a session marks an item as its own before investigating it, and Paperclip's split between a sub-item and a real dependency both shipped for a while and are gone. Tracker assignment now proves nothing about who holds a lane.

## Ideas read and rejected

I write the rejections down so the same argument does not get reopened.

**Design approval before every task.** Superpowers' `brainstorming` gates work behind a human approving the design, including tasks it calls too simple to need one, and its `writing-plans` asks the owner to confirm the plan and pick the execution machinery. Settled small work gets no confirmation turn here.

**The exhaustive interview.** `grilling` gave SkipHow its question frontier: ask what is answerable now, recommend an answer, recompute after the replies. Its walk through every branch of a design tree, its compulsory fact-finding delegates and its final confirmation did not come along. SkipHow stops at the first point where nothing material is open and never asks what the project or a source can settle. Read again on 2026-12-17 at `61703f8`, `grilling` says finding facts is the agent's job, never the user's. The everyday skill now says the same, and where a sign-in stops the agent, it asks for access that lasts rather than for the fact, so the next session does not ask again.

**The owner approving engineering shape.** `to-spec`, `to-tickets`, the setup interview, and a spec-to-tickets chain each make the owner supervise a specification, ticket granularity or a sequence of engineering steps. SkipHow owns all of that.

**Technical menus.** `finishing-a-development-branch` halts on a three-way choice between merging, opening a pull request and doing nothing. `improve-codebase-architecture` and `retro` end by handing the user candidates to pick from. Here the CTO decides and carries the change through. The typed-confirmation ritual for discarding work went too, because the grant rule for material deletion already covers it.

**New record formats in someone else's project.** `triage`'s `.out-of-scope/` directory, the architecture skill's HTML report, `idea-refine`'s "not doing" list, `wayfinder`'s map and one-ticket-per-session rule, a dated handoff file per branch, and Ponytail's debt ledger each add a record the owner keeps paying to read. SkipHow uses the project's own tracker, and Git holds what Git can hold. The purpose of `.out-of-scope/` survives: tracked work searches closed records, so a refused idea is reported as refused instead of built.

**Coordination runtimes.** GSD's state locks, Paperclip's leases and budgets, `claude-presence`'s resource claims, `mcp_agent_mail`'s file reservations, and the port arbitration in Paperclip and humanlayer are code. Leases outlive their operation and claims outlive a dead session, and SkipHow ships no runtime to manage them. Prose cannot establish who owns a port.

**Fixed counts and tiers.** Superpowers' three-tier model table, fix-round escalation, round caps, fifteen-line return cap and report file per assignment, and GSD's numeric guards, per-task commits, checkpoint records and blanket stash ban stop or pad work at a number, and a cap can hide findings. SkipHow routes each delegate by consequence and cost.

**Stopping on every blocker.** Superpowers' `executing-plans` stops to ask whenever something blocks. The kernel keeps independent work moving while one part waits.

**Forcing the agent to keep going.** Anthropic's [`ralph-loop`](https://github.com/anthropics/claude-plugins-official) plugin, [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)'s persistent mode, and [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)'s todo continuation enforcer restart a stopped turn from a hook or loop and keep its state in files. On 2026-12-07 a GitHub issue search found 141 issues about ralph in the plugin repository and 195 with the phrase "stop hook" in oh-my-claudecode, among them loops that ignore cancel, state files with mismatched names, and a mode armed but never enforced. SkipHow ships no runtime to own those failures, and it took wording from this family instead of machinery. Every's [compound-engineering](https://github.com/EveryInc/compound-engineering-plugin) `lfg` does reversible work and shows it for correction, stopping only for an irreversible action outside the grant. Karpathy's [autoresearch](https://github.com/karpathy/autoresearch) tells the agent not to ask whether it should continue, because the person may be away. The kernel's Done names the offer and the request for leave as things granted work never waits on.

**A mandatory clarification round.** [Spec Kit](https://github.com/github/spec-kit)'s `clarify` asks up to five targeted questions before planning and writes the answers into the specification, and its `specify` keeps at most three open questions and records informed guesses for the rest as assumptions. SkipHow asks only when plausible answers differ on an owner choice that neither the owner's words, an accepted decision, the product's handling of the same case for the same people, nor a verifiable fact settles, whenever that arises, and writes no specification for it.

**Approving the agent's product calls at a gate.** Read at their heads on 2026-12-07, gstack's `plan-ceo-review` stops for approval of every scope change, its `autoplan` lists the agent's taste calls at one final approval, and Superpowers' `brainstorming` holds building until the person approves the design. Each adds a turn to every plan. SkipHow took the labelling without the gate. Every's compound-engineering lists the bets the agent made without asking, Superpowers marks what the agent filled in as its own, because "a default they never heard is one they couldn't reject", and Matt Pocock's `grilling` looks facts up instead of asking them. Here the lead names the product choices it settled in the specification and the report, where the owner can overturn them without a gate.

**A learning loop that files its own lessons.** Read on 2026-12-17 at `febc380`, Every's [compound-engineering](https://github.com/EveryInc/compound-engineering-plugin) `ce-compound` skill captures a lesson only after a wrong belief was corrected, prefers a test or lint rule to a note, files notes in `docs/solutions/` by category from templates with closed fields such as problem type and severity, and in interactive use shows a proposed `AGENTS.md` or `CLAUDE.md` edit and asks before making it. [Warp's improver](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude) runs on a schedule, turns human feedback into a small skill edit, and opens it as a pull request a person approves. Anthropic's [Claude Code memory documentation](https://code.claude.com/docs/en/memory) adds an instruction when Claude makes the same mistake a second time, and keeps a separate auto memory per repository. SkipHow took the correction as the trigger, the owner's approval of the exact line, and a repeated correction as the sign that a line failed. It left out the solutions directory and its categories, a record the owner keeps paying to read, the scheduled improver, which is a runtime, and one host's memory as the store, which another agent never reads. Every's preference for a test or lint rule needed nothing new, because the kernel already writes instructions only for what code and tooling cannot show.

Read on 2026-12-21, the [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) paper keeps an agent's lessons as itemized bullets that a curator updates in place, with helpful and harmful counters and de-duplication by embeddings, after finding that whole rewrites collapse the context and that prompt optimizers drift toward short, generic text. Anthropic's [skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) builds evaluations before writing and tests each change with a fresh instance on real tasks. Its [`skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) reruns every test case after an edit against a baseline, the original or the previous version, and warns against changes fitted to the test examples, and its [context engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) prefers a few canonical examples to a list of edge cases. SkipHow took a rule stated at its cause rather than per case, edits in place, concrete criteria and examples kept through any shortening, and a fresh agent redoing the corrected part after a repeated correction. It left out the counters and de-duplication, which need a runtime, and a standing evaluation suite per instruction, which the owner would pay for on every edit.

**Standing roles and scores.** Autonomous PM's assumption mapper, BMAD's personas and Mesa's fixed roles keep a role alive between tasks, and score tables make guesses look like measurements. SkipHow argues order in sentences.

**A command surface.** Slash commands in the shape Addy Osmani's repository uses were built for SkipHow and removed before release. Half of them restated policy the methods already carried, and Codex plugins have no command surface.

**Test policies that only add.** Defense in depth at every layer, coverage floors, a regression test for every bug, blanket DRY, and "build the check before writing the rule" each add code that stays. So does a separate coding-standards file for reviewers. A test here has to name the break it would catch, and code shape goes to the linter the project already runs.

**Shortest code as the goal.** Ponytail's line-count objective, unconditional native reuse and intensity modes optimize something other than the owner's result. SkipHow keeps the accepted behavior and minimizes total cost.

**A switch saying humans write code here.** It would make the kernel's account of every branch depend on configuration nobody maintains. A project where a human writes code is a reason to reopen the decision.

## The adoption rule

An idea from another project becomes a playbook method or a kernel rule only when it answers an observed task need or protects a high-risk boundary. Good practice somewhere else is not enough. The default stays the least process that reaches a fresh, verified result while keeping the owner's authority and unrelated work intact.

The reasoning behind each surviving rule is in [decision history](decisions.md), and what real runs have shown is in [current evidence](evidence.md). The per-release reading notes, with source revisions and dates, are in the [pre-cleanup snapshot](https://github.com/mzored/SkipHow/blob/72aef4540d30d3639a2f63af6663971345c6dc5a/docs/prior-art.md) and, for the newest releases, in [this file's history](https://github.com/mzored/SkipHow/blob/2f72c7f/docs/prior-art.md).
