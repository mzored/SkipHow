# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

## 9.2.0 (2026-12-30)

### What the owner says is true is checked before work rests on it

- `skiphow-everyday` checks what the owner says is true, about themselves included, before a plan or a recommendation rests on it. It looks for evidence for and against the claim, says when it is wrong, and when nothing confirms it, says so and makes the plan hold even if the claim is false. An objection gets the same check before the agent agrees with it, and advice given on evidence changes only with the change and its support named. Goals, tastes, and decisions need no proof. This replaces the one sentence that told the agent to say when the owner's premise is wrong.
- The CTO kernel gains the same rule for projects, in Decisions: why something breaks, what users do, or that two stock lines are one product is a claim to check, not a decision. When nothing confirms it, the agent says so and chooses a path that does no harm if it is false, not code for both cases.
- The outcome contract, owner guide, and decisions describe the change.

### Why

The old sentence worked only once the error was visible. The owner reported that an agent took their word that their legs are strong and built a training program without leg work. That conversation was not in the transcripts searched, so the report is the source.

The kernel had no such rule. It calls a reviewer's or delegate's finding a claim to check, and said nothing of the owner's own statements of fact. A project transcript shows the same failure under SkipHow 7.0.9: a stock count listed two products on separate lines, the owner answered that they were the same, and the agent pointed one product's production recipe at the other's stock without checking. The owner corrected it eight days later, before any sale used it. In two other projects the owner asked the agent not to take their word for it. The kernel's version covers any work, not only plans and recommendations, and is shorter: it does not ask for the support behind changed advice to be named. It asks for a path that does no harm because "make the plan hold even if it is false" would read in code as a call for fallbacks, which the Engineering standard forbids.

### Checks and evidence

- This is a minor release: the agent checks more before acting and may report a claim it could not confirm. No authority, protected action, or default side effect changes, so installed projects stay compatible.
- The kernel is 10,821 characters and the everyday skill 11,485, each against the 15,000 limit.
- One independent review found four problems, all confirmed against the files. Three are fixed. The kernel's example, that two records are the same, could be a decision about business meaning, which is the owner's, so it now names a case that can only be a fact. This entry said the kernel's wording differed in one place, and it differs in three. The outcome contract linked only the product playbook, which does not carry the rule. The fourth is open for the owner: the replaced sentence covered any everyday work, while the new one names plans and recommendations, so a wrong premise in a letter or a form is no longer named. The fixes are narrow, so no second round ran.
- `python scripts/check.py` and `git diff --check` pass. The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 9.1.1 (2026-12-21)

### A deferred finding is recorded where the next session looks

- The kernel says where the record of a deferred finding goes. What stays owed after a run, such as a deferred finding, goes with its reason and what resumes it into a record the work may write and its audience reads, and that a later session reads, by default the project's tracker. A delegate returns it to the lead instead. The report alone holds it only where there is no such record, and says so. Where the Engineering standard defers a finding, it now points at that sentence in Done instead of saying only "record why".
- The outcome contract says the same.

### Why

In a field session on 9.0, a lead fixing a host fault found a second, smaller one whose fix needed a production database restart. It deferred that finding for the protected action, as the kernel allows, and wrote it only into its final report. The owner had to ask whether it had been recorded. The transcript shows two things. The lead never opened the tracked-work playbook, which requires a tracker record for a deferred finding. And it weighed the choice, noting that it was not sure the next operator would see the report. The kernel said "record why" without saying where, and its Done section accepted the report as the record. [The kernel decision](docs/decisions.md#one-kernel-holds-every-project-invariant-and-workflows-and-playbooks-hold-method) holds that correct behavior must not depend on opening an optional file, so the destination now stands in the kernel, and the playbook keeps what the record contains. 9.1.0 left both sentences unchanged.

### Checks and evidence

- This is a patch release. The outcome contract already promised a deferral record that says what resumes it. The tracked-work playbook already put obligations that outlast a run in the tracker after an audience check, and delegation already left records to the lead. The kernel now states where the record goes.
- The kernel is 10,256 characters, against the 15,000 limit.
- One independent review found three problems, all confirmed against the files and fixed. The new sentence dropped the limits of the record named just before it, who may write it and who reads it, so a read-only request or an unsafe audience could get a tracker record. It named a pending check as its own kind of record and let a delegate write records the lead keeps. And this entry claimed more had already been promised than had. The fixes are narrow, so no second round ran.
- `python scripts/check.py` and `git diff --check` pass. The owner runs no paid model sessions, so none ran. The changed behavior remains `UNVERIFIED`.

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
