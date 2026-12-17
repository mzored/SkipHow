# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

## 8.0.3 (2026-12-17)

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

## 8.0.2 (2026-12-17)

### Merged work the host already retires is left to it

- The integration playbook's cleanup step leaves merged branches and worktrees to whatever runs after a merge in the current environment and retires them: a host job its instructions describe, a project automation the merge triggers, or the Git host's branch deletion. The agent does not wait for it and removes only what it does not cover. A project script nothing there runs covers nothing, and a merged leftover still present after that job's cycle is the agent's to remove. A workspace the host made counts as the agent's own under the same rule. Whatever it removes, it names exactly, never by a pattern or sweep that could reach another lane.
- The owner guide and decisions describe the change. The repository instructions point release cleanup at the playbook and note that GitHub deletes a merged pull request's branch here.

### Repository

- The optional `agent-verify` host-queue adapter is gone, with its calls in `scripts/check.py` and `scripts/check_hosts.py`, its tests, and its paragraph in the repository instructions. The host tool that provided `agent-verify` no longer ships it, so the adapter had nothing left to call.
- A version bump edits `VERSION` and the two plugin manifests the hosts read, which `scripts/check.py` holds equal to it. The three eval ledgers no longer carry a `package_under_test` copy, and the evidence page no longer names the current version. The evidence ledger, the evaluation corpus index, the README, the guide, and decisions no longer state case, scenario, or workflow counts by hand. The evidence page's scenario count stays, checked against its ledger.
- This file keeps the latest releases, and GitHub Releases keep every release's notes. A non-blocking lint in `scripts/check.py` names the file when it holds more than three.

### Why

A retrospective over the owner's last 30 days of sessions confirmed four costs. On the owner's machine a host job retires merged branches and `.worktrees/` checkouts every five minutes, yet in two sessions on another project agents removed them by hand five times; the host's permission classifier denied two of those commands, and one deleted another pull request's remote branch. The `agent-verify` adapter had no tool left to call. Each release edited the version in eight files, and prose counts went stale between releases. Release sessions read this whole file, then over 85 KB, to copy the entry format.

### Checks and evidence

- This is a patch release. The cleanup change drops a step the host already performs; authority and protected-action boundaries are unchanged.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 8.0.1 (2026-12-17)

### Fewer questions the agent should have answered itself

- In the CTO kernel, facts the agent can look up join engineering, models, effort, and delegation as its own, and it never asks the owner for any of them. The everyday skill already said this for work outside code.
- The kernel's Done section no longer lets a part or a finding the lead can carry go to the owner as a task, as it already kept them from a session the owner must start, and says that a closing question is no exception: work the grant covers is never offered or put to the owner for a go-ahead at the end of a message either. The everyday skill says the same, and never hands the owner a step it can take.
- The integration playbook no longer tells the lead to show a change and say what delivery would add when the change could read as either iteration or delivery. The kernel's iteration rule already settles both sides: work stays local while the owner iterates, and delivery starts when they ask, name a destination, or accept with nothing more to send.
- A run removes what it created once that is integrated, whatever the request, so a question that fixed a bug in 8.0.0 also clears its own branch and worktree. Leftovers of earlier sessions are still retired only under a change request.
- The tracked-work playbook no longer calls a status request read-only in a bare sentence that left out the kernel's bug-fix rule. A status request, like reconciliation, corrects only records the request authorizes, resumes no unfinished work, and retires no leftover of an earlier session.
- To make room, three kernel sentences are shorter. "Installing or selecting SkipHow" joins the list of broad words that grant nothing. The account of parts, branches, and findings goes in "a record the work may write" instead of a list of record kinds. A finding no longer says "a reviewer's included", since the review playbook opens before acting on findings and treats each one as a claim. "One regression test" is now "a regression test".
- The owner guide, outcome contract, and decisions describe the change.

### Why

The owner asked whether other hard-coded logic, like the read-only rule 8.0.0 changed, keeps agents from acting as a CTO and their staff would. A scan of the owner's 201 sessions from 2026-12-07 to 2026-12-17 found 131 owner replies that showed a question was unnecessary. Most ran on 7.0.x and 7.1.x, and none on 8.0.0. The largest groups were technical choices (33) and facts the agent could look up (20), then go-ahead to fix a problem the agent found, cleanup, the next step, delivery, and steps the agent handed the owner though it could take them, such as creating chat topics. Many questions came at the end of a message, where the Claude desktop prompt counts a go-ahead to fix, commit, or push as the owner's call and offers buttons for it. Two iteration sessions repeated a push offer eleven and about twenty-seven times while the owner kept sending feedback, under the integration sentence this release removes.

A read of every shipped file for rules that make the agent wait, ask, or hand work back found the integration sentence, the cleanup gap, and the bare status sentence. It also found rules that stay because a recorded decision keeps them: one review pass, one question round, the confirmation before writing to the owner's user instructions, the confirmation of an owner-correction line, and the fast-fixes workflow's one line on what delivery would add after acceptance, which that workflow exists to hold. Counts in method text, such as sketching two shapes for a consequential interface and reusing a timed-out wait once, cost the owner no turn and stay.

### Checks and evidence

- This is a patch release. It restores what the outcome contract already promised: technical choices and facts the lead can look up never go to the owner, and work the lead's grant covers never waits on a go-ahead. Authority and protected-action boundaries are unchanged. The kernel is 9,898 characters, the everyday skill 9,887, the tracked-work playbook 9,388, and the integration playbook 8,196, each against the 9,900 limit.
- One independent review inside the working session found two problems, both confirmed against the files and fixed. The kernel's new clause forbade handing the owner any part or finding, including steps only the owner can take, such as installing the plugin, which the setup playbook asks the agent to name; it now covers what the lead can carry. Merging the status sentence applied "retires no workspace" to a status request whose bug fix must clear its own workspace; it now says no leftover, as the integration playbook does. The fixes are narrow, so no second round ran.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.
