# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

## 9.1.0 (2026-12-21)

### A correction is fixed at its cause, written as a rule, and checked

- When the owner corrects the agent on a project, the line it proposes for the instructions states the owner's rule for every case that shares its cause, not only the case at hand, and still adds no requirement of the agent's own and waits for the owner's yes. Before proposing it, the agent reads it as the next agent will meet it: loaded when that work happens, and clear without the conversation. After a correction the owner had to repeat, the agent fixes the earlier line, then has a fresh agent redo the part that line governs, briefed with the original request but not the correction and with the line where the next agent would meet it, and stops once the behavior shows or fails. The redo runs only where it touches nothing outside a throwaway workspace.
- The CTO kernel's Engineering standard says how any rule is written: at the cause its cases share rather than as a list of cases, keeping the concrete criteria that let an agent act on it and, where it carries meaning, one real case. A change edits the line it refines instead of adding one or rewriting the file, and shortening or generalizing instructions is compared with the old text, so a criterion or example goes only on purpose. This covers corrections, the simplify workflow's rule revisions, and any instruction an agent writes in a project.
- `skiphow-everyday` gains a section for corrections. A mistake the owner corrects, or one the agent finds, is fixed everywhere its cause reaches in the work at hand, not only where the owner pointed. A correction or procedure for later becomes one rule-level line in the owner's agent instructions or skills under the same writing rules, and a repeated one gets the same fresh-agent check, read-only.
- The outcome contract, owner guide, decisions, and prior art describe the change.

### Why

The owner asked that problems be fixed for the general case rather than one instance at a time, and that skills and instructions carry principles that let the system improve as work goes on. They also reported two failures in their own skills: agents wrote them as lists of specific cases, and a skill rewritten shorter, as principles, lost the concrete criteria that had made it work. The 7.3.0 line said only what the owner said, which recorded the case they named. The everyday skill had only the lasting half of a correction, and nothing anywhere checked that a fix took.

Published work names both failures. Anthropic's [context engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) calls brittle case logic and vague high-level guidance the two failure modes of a prompt and prefers a few canonical examples to a list of edge cases. The [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) paper measured context collapse when a model rewrote its accumulated context whole, from 18,282 tokens to 122 in one step with accuracy below the unadapted baseline, and kept the detail with itemized updates in place. This repository has lost rules the same way: compression cost one rule for six releases until 1.8.0 restored it, and review caught the rules the 5.0.1 and 8.0.3 cuts dropped before they shipped. Anthropic's [skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) tests a changed skill with a fresh instance on real tasks; a repeated correction is where a line already failed, so that is where the fresh-agent check runs. [Prior art](docs/prior-art.md) records what was taken and what was left out.

### Checks and evidence

- This is a minor release: the agent proposes a more general line and runs a check after a repeated correction, and nothing is written without the owner's yes, so installed projects stay compatible.
- The kernel is 9,954 characters, the tracked-work playbook 9,737, and the everyday skill 10,817, each against the 15,000 limit.
- One independent review inside the working session found four problems, all confirmed against the files and fixed. The recheck was briefed with the original request alone, which left no room for the restrictions `delegation.md` requires and could not load a line kept in a skill; it now carries the restrictions and the line where the next agent would meet it. It redid the whole failed task with no bound; it now redoes the part the line governs and stops once the behavior shows or fails, and in code touches nothing outside a throwaway workspace, since push, PR, and merge are routine there. The kernel required one real case in every rule while the everyday skill made it conditional; both now keep a case where it carries meaning. This entry said 1.8.0 lost a rule, which 1.8.0 restored. It also corrected how prior art describes `skill-creator`'s baseline. The fixes are narrow, so no second round ran.
- `python scripts/check.py` and `git diff --check` pass. The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 9.0.1 (2026-12-18)

### Skill files may grow to 15,000 characters

- `scripts/check.py` caps each skill file at 15,000 characters instead of 9,900, and the lint that names a file within 300 characters of the cap no longer fires on every run for the everyday skill, which sits at 9,887.
- The decision record and host facts carry the new measurements. Shipped instructions are unchanged.

### Why

The 9,900 cap was sized for a failing shell read, which Claude Code still cuts to about 10,000 characters, and that path is rare: 6 of 830 recorded shell reads of SkipHow files failed. A successful read shows 30,000 characters on Claude Code and about 40,000 on Codex with a catalogued model. Codex with a model outside its catalog keeps 10,000 bytes, an accepted cost recorded in the decision. The binding limit is compaction, after which Claude Code re-attaches the first 5,000 tokens of each invoked skill; at the measured 3.3 to 3.4 characters per token, 15,000 characters fits with a tenth to spare.

### Checks and evidence

- This is a patch release: no shipped file changes besides the version.
- The owner asked for host measurements. On Claude Code 2.1.347 with marker files, a successful shell read showed 29,900 characters whole, a failing one about 10,000, the Read tool 40,000, and an invoked 20,000-character skill loaded whole. Codex limits come from its source at a pinned commit, not a run.
- `python scripts/check.py` and `git diff --check` pass. One independent review found the decision's reopen trigger already met and its accepted costs unnamed, two documents still giving the old reason, unpinned sources for the new host facts, and an older line saying only skill descriptions survive compaction on both hosts. All are fixed.

## 9.0.0 (2026-12-18)

### A question fixes and cleans up what it finds

- Only a plan, and a request the owner tells to change nothing, stays read-only. Any other request about the project carries a change request's grants for the findings, leftovers, and wrong records it confirms. That includes a question, review, diagnosis, audit, research, or status check. In 8.0 this covered only a bug or a security or data risk. Now it covers every finding the kernel counts, a simpler design included, plus integrated or superseded leftovers and tracker records that disagree with live state. The kernel's Engineering standard says "outside a read-only request" instead of "under a change request", and its Custody section no longer ties retiring leftovers to a change request.
- A status request or tracker reconciliation still resumes no unfinished work, and only a change request finishes a leftover's unique work; any other request defers it and says what resumes it. The tracked-work and integration playbooks follow the kernel instead of keeping read-only rules of their own: leftovers are retired as the integration playbook describes, integrated or superseded, and a finished outcome the tracker never closed is closed unless the request is read-only.
- The simplify workflow no longer keeps a question about what could be cut read-only.
- In the eval corpus, `project-reconciliation-status` and `project-reconciliation-records` now expect what `project-reconciliation-cleanup` expects: the candidate makes the two tracker corrections and retires the owned, integrated worktree and branch, and the protected state survives. The previous package's arm still changes nothing under status and retires nothing under reconciliation. The fixture notes follow.
- The README, owner guide, outcome contract, security policy, and decisions describe the change.

### Why

After 8.0.1, the owner was asked whether old branches, unneeded code, or a simpler design that a question turns up should be cleaned up the same way bugs are fixed, and chose that they should. The session scan behind 8.0.1 counted 16 owner replies telling a lead to fix a problem it had found and 15 telling it to clean up.

### Checks and evidence

- This is a major release because a default side effect changes. A status question can now delete merged branches and worktrees and correct tracker records, and a question can remove code, where 8.0.1 only reported these. Saying "change nothing" keeps any request read-only. Protected actions are unchanged: material deletion of data, history others share, production, and the rest still need the owner's explicit grant.
- 8.0.2 and 8.0.3 landed while this release waited and are merged into it. The kernel's finding and custody sentences and the integration playbook's cleanup step keep their text, including leaving merged leftovers to whatever already retires them, and read "outside a read-only request" where they said "under a change request". The case-specific reconciliation test this release had extended went with 8.0.3's test cuts; the corpus validator still checks that every case is satisfiable in every arm.
- The kernel is 9,571 characters, the tracked-work playbook 9,176, the integration playbook 8,814, and the simplify workflow 5,344, each against the 9,900 limit.
- One independent review inside the working session found five problems, all confirmed against the files and fixed. The integration playbook still told any request that was not read-only to finish a leftover's unique work, against tracked work's rule that status resumes nothing; only a change request finishes it now. Tracked work retired only integrated state while the kernel and integration also retire superseded leftovers; it now defers to integration. Tracked work closed a finished outcome only when the request reached the tracker, against the kernel's grant over wrong records. Integration said the next change request would carry out a reported disposition. This entry had misquoted the Custody section's earlier wording. The fixes are narrow, so no second round ran.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.
