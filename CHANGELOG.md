# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

## 9.2.1 (2026-12-31)

### "Cheapest" covers everywhere the owner can buy

- `skiphow-everyday` already told the agent to say what it verified and what it assumed. That sentence now says that "cheapest", "best", and "not available" are claims about everywhere the owner can buy, every country on their route included. Before writing one, the agent checks the places still missing or names them in the same sentence.

### Why

The owner reported that an agent named one country as the cheapest place to buy without opening shops in another country on the owner's route, and did not say so. The owner put off the purchase on that word. A lower price later turned up in the unchecked country, when delivery in time was no longer certain. The rule was loaded and did not act, because "cheapest" did not read as a claim about every place at once. The owner decides on that word and cannot see the gap behind it. The report is the source; no transcript was searched.

### Checks and evidence

- This is a patch release: it makes an existing duty concrete, and no authority, protected action, or default side effect changes.
- The everyday skill is 11,769 characters, against the 15,000 limit.
- The change is one sentence, so it had a self-review and no independent one.
- `python scripts/check.py` and `git diff --check` pass. The owner runs no paid model sessions, so none ran. The changed behavior remains `UNVERIFIED`.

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
