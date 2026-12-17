# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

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

## 8.0.3 (2026-12-18)

### The kernel has room for the next change

- The CTO kernel drops sentences that repeated text the agent already has, and is 9,571 characters against the 9,900 limit, down from 9,898. Its opening goal repeated the skill description. The delegation sentence repeated the brief rule in the delegation playbook, which the kernel already requires before every dispatch. The finding rule's examples restated the sentence before them, and the owner's decisions no longer repeat the protected actions.
- The kernel's custody rule now matches the integration playbook from 8.0.2: a change request retires integrated or superseded leftovers that nothing else retires after a merge, and leaves the rest to the host job, project automation, or Git host that does.

### Repository

- `scripts/check.py` keeps the checks a user, a host, or a reader would notice breaking: the package ships only skills and their notices and declares no hook or tool server, loads from both catalogs, and installs on every filesystem, skill files fit one read and reach their references, links resolve, versions align and rise with every package change, shipped text names no provider model ID and no file names a home directory, the evidence page states the ledger's scope, and the tests pass. It drops wording pins and the schema checks the pinned Codex validator already runs, and takes about a second instead of fifteen.
- Without `--base`, uncommitted package changes on a tagged commit are now compared with that commit's own tag, so they need a later `VERSION`; the check used to compare them with the previous tag and pass them. A clean tagged commit, as the release workflow checks it, is still compared with the previous tag. Pull-request and `main` CI pass `--base` and were unaffected.
- The skill-size lint covers every skill file, the kernel included, and names one within 300 characters of the limit.
- Tests of the checks, the host tooling, and the eval tooling are gone, and so are the lexical pins on kernel wording. The corpus test keeps the satisfiability validator, re-derives each retained receipt directory's claim statuses, checks that no ledger label or summary count outruns the recorded runs, and scans every retained receipt file for private data. Scripts and tests are 158 KB instead of 463 KB, and the suite has 61 tests instead of 354.

### Why

The kernel sat 2 characters under its limit, so every edit became a hunt for text to cut; one session wrote eight throwaway scripts to fit a 159-character addition. The limit itself holds: Claude Code cuts a failing command's output near 10,000 characters, and agents read skill files with chained shell commands. Scripts and tests had grown to more than three times the size of the package they check, and most of the test code tested the checks and tools themselves.

### Checks and evidence

- This is a patch release. Authority and protected actions are unchanged: the removed sentences repeated text the agent already has, and the custody line says what the integration playbook has said since 8.0.2.
- One independent review found seven qualifying defects in the first candidate, all fixed: dropping the package allowlist would have let it ship hooks, servers, extra manifest components, or a symlinked directory; the version check passed every tagged commit; the custody line lost the playbook's condition; the retained-receipt privacy scan and the ledger-label check were gone while the docs still claimed them; the kernel lost the revision-level cue on untrusted instructions; and the pin reader broke on comments.
- A second round found three more, also fixed: a skill's Codex metadata could still declare a tool server, per-host and per-arm counts went unchecked, and the privacy scan read ignored files such as `.DS_Store`. The fixes are narrow and each was shown to fail on its broken input, so no third round ran.
- The owner runs no paid model sessions, so none ran. Model behavior remains `UNVERIFIED`.
