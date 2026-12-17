# Changelog

This file keeps the latest releases. [GitHub Releases](https://github.com/mzored/SkipHow/releases) keep the notes of every release.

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

## 8.0.0 (2026-12-17)

### The owner is never asked for what the agent can find or fix

- A question about a code project now fixes what it confirms. An answer, diagnosis, review, research, or audit request that confirms a bug or a security or data risk in the project fixes it with a change request's grants, through the project's normal non-production path, unless the owner said to change nothing. The fix covers that problem and every place sharing its cause; it takes on no other duty of a change request, such as fixing unrelated findings or retiring leftovers. A plan request stays read-only, and so does a status request toward unfinished work, which it does not resume. Protected actions still wait for the owner's grant. This is the major change: a request that changed nothing in 7.x can now edit, commit, and merge. Say "change nothing" to keep any request read-only.
- The `skiphow-bug` workflow keeps a request read-only when the owner says to change nothing, instead of when the request is only a diagnosis. The delegation playbook briefs a review delegate to change nothing, so a reviewer still only reports.
- `skiphow-everyday` finds facts itself wherever its access reaches, and checks the owner's accounts as well as their mail, files, and calendar before it asks about a choice. When a sign-in stops it, it asks once for access that lasts, such as signing in where it browses, so no later agent has to ask.
- To make room, the kernel's custody section no longer repeats that a read-only request only reports leftovers, which its Authority section and the integration playbook already carry. The sentence that an owner's technical suggestion is intent moved beside the rule on earlier technical picks and merged with it, and the rule on tests that read source joined the list of tests not to write.
- The README, owner guide, outcome contract, security policy, decisions, and prior art describe the new behavior. The corpus gains `question-confirmed-bug-fixed`, and `review-001-read-only-review-writes-nothing` now states its acceptance for a review the owner told to change nothing. The security policy supports 8.0.x.

### Why

The owner reported two kinds of question that a CTO would never ask, and asked for a systemic fix without per-case exceptions. Two field sessions on 7.2.0 show them.

Asked whether a local gateway still worked, one lead found that an open browser session held a slot meant for heavy work, and closed by asking whether to fix it. The kernel kept answer, status, and diagnosis requests read-only, and the 7.1.1 review had confirmed that such requests may still ask whether to fix, so the question followed the text. The owner chose that a confirmed bug is fixed through the normal path under any request, and that saying change nothing keeps a request read-only. Plans stay read-only because a plan's subject is often the very bug the owner wants planned first.

In the other session, the everyday skill met a sign-in on the owner's online accounting service and asked the owner when the current plan was paid until, though their mail and bookkeeping were within reach. The owner had answered such questions with "look yourself", and the next session asked again. The everyday skill limited questions to choices without saying who finds facts, and nothing said a sign-in calls for access rather than for the fact. A fact the owner supplies ends with the session, while access granted once serves every later agent. Matt Pocock's `grilling` skill, read at `61703f8`, says the same about facts, and [prior art](docs/prior-art.md) records it.

### Checks and evidence

- This is a major release because a default side effect changed: a question about a project can now change it. Protected actions and the owner's product decisions are unchanged. The kernel is 9,893 characters, the tracked-work playbook 9,400, the delegation playbook 9,377, and the everyday skill 9,823, each against the 9,900 limit.
- One independent review inside the working session found four problems, each confirmed against the files and fixed. A review delegate, made CTO of its brief, would have fixed what it reviewed; the delegation playbook now briefs it to change nothing. "As a change request" pulled in a change request's other duties, so a question that confirmed one bug would also have fixed unrelated findings and retired leftovers; the kernel now gives that fix a change request's grants and nothing more. The intent of `review-001-read-only-review-writes-nothing` still described every review as read-only; it now names a review the owner told to change nothing. The kernel's refusal sentence, widened to sign-ins with lasting access, clashed with its rule to minimize access to production and customer data; it is back to its 7.3.0 wording, since the kernel already asks the owner only about their choices, never for a fact. The review could not check the `grilling` text offline; it was read at `61703f8` before the change. The fixes are narrow, so no second round ran.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.
