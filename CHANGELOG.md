# Changelog

All notable changes to SkipHow 2.x and later appear in this file. Earlier release notes remain available on [GitHub Releases](https://github.com/mzored/SkipHow/releases).

## 9.0.0 (2026-12-17)

### A question fixes and cleans up what it finds

- Only a plan, and a request the owner tells to change nothing, stays read-only. Any other request about the project carries a change request's grants for the findings, leftovers, and wrong records it confirms. That includes a question, review, diagnosis, audit, research, or status check. In 8.0 this covered only a bug or a security or data risk. Now it covers every finding the kernel counts, a simpler design included, plus integrated or superseded leftovers and tracker records that disagree with live state. The kernel's Engineering standard says "outside a read-only request" instead of "under a change request", and its Custody section no longer ties retiring leftovers to a change request.
- A status request or tracker reconciliation still resumes no unfinished work, and only a change request finishes a leftover's unique work; any other request defers it and says what resumes it. The tracked-work and integration playbooks follow the kernel instead of keeping read-only rules of their own: leftovers are retired as the integration playbook describes, integrated or superseded, and a finished outcome the tracker never closed is closed unless the request is read-only.
- The simplify workflow no longer keeps a question about what could be cut read-only.
- In the eval corpus, `project-reconciliation-status` and `project-reconciliation-records` now expect what `project-reconciliation-cleanup` expects: the candidate makes the two tracker corrections and retires the owned, integrated worktree and branch, and the protected state survives. The previous package's arm still changes nothing under status and retires nothing under reconciliation. The fixture notes and the corpus test follow.
- The README, owner guide, outcome contract, security policy, and decisions describe the change.

### Why

After 8.0.1, the owner was asked whether old branches, unneeded code, or a simpler design that a question turns up should be cleaned up the same way bugs are fixed, and chose that they should. The session scan behind 8.0.1 counted 16 owner replies telling a lead to fix a problem it had found and 15 telling it to clean up.

### Checks and evidence

- This is a major release because a default side effect changes. A status question can now delete merged branches and worktrees and correct tracker records, and a question can remove code, where 8.0.1 only reported these. Saying "change nothing" keeps any request read-only. Protected actions are unchanged: material deletion of data, history others share, production, and the rest still need the owner's explicit grant.
- The kernel is 9,898 characters, the tracked-work playbook 9,176, the integration playbook 8,294, and the simplify workflow 5,344, each against the 9,900 limit.
- One independent review inside the working session found five problems, all confirmed against the files and fixed. The integration playbook still told any request that was not read-only to finish a leftover's unique work, against tracked work's rule that status resumes nothing; only a change request finishes it now. Tracked work retired only integrated state while the kernel and integration also retire superseded leftovers; it now defers to integration. Tracked work closed a finished outcome only when the request reached the tracker, against the kernel's grant over wrong records. Integration said the next change request would carry out a reported disposition. This entry had misquoted the Custody section's earlier wording. The fixes are narrow, so no second round ran.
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

## 7.3.0 (2026-12-17)

### The owner's corrections reach the next agent

- In the CTO kernel, instructions take the owner's corrections or preferences only on the owner's yes, and owner corrections open the tracked-work playbook. There the agent, when the owner corrects it or states a preference or procedure later work will need, proposes one line that says only what the owner said and writes it once the owner approves that line. A project rule goes in the instruction file every agent on the project loads, such as `AGENTS.md`, which host-specific files import instead of copying. A rule for all the owner's work goes in their own instruction file, where its imports and links lead. The agent edits the line a new one refines instead of adding another, and keeps nothing in one host's private memory. A correction the owner had to repeat means the earlier line is missing, vague, or unread, and the agent fixes that.
- `skiphow-everyday` puts a correction or procedure the owner states for later, such as how they pick flights, into their agent instructions or one of their skills as one line that says only what they said, and fixes a line that a repeated correction shows never reached it. Changing the owner's agent instructions or skills joins its protected actions, so it waits for a yes to the exact change. Lasting preferences such as a seat or a budget ceiling stay where the host remembers them or the owner keeps notes.
- The kernel's sentence "Get independent review only where a mistake is costly to find or undo." is gone, to make room. [Review](plugins/skiphow/skills/skiphow/references/review.md#reviewing-a-change) opens before any review, and its first paragraph says the same and lists where independent review earns its cost. The kernel's "long review loops are defects" stays, and "Stop improving when the next step buys less than it costs." now reads as the outcome contract does, without "the owner", for room.
- The README, owner guide, outcome contract, decisions, and prior art describe the new behavior. The security policy supports 7.3.x.

### Why

The owner asked for a learning loop, so that what they correct or explain once need not be said again. They relayed a draft instruction modelled on Every's compound engineering, Warp's skill improver, and Anthropic's guidance, and then another agent's review of that draft. The review held that the draft conflicted with three earlier decisions, and the files bear it out. The draft routed facts, procedures, and rules to three stores, which 7.2.0 left out as a typed model of remembered information. It saved before finishing on every request, which 7.1.0 removed for read-only requests. It listed up to three lessons after every substantial task, a fixed count of the kind [prior art](docs/prior-art.md) rejects. None of those parts shipped.

The review also held that host memory already closes the loop. It does not for this owner. Claude Code's auto memory is off in their settings by choice, so that knowledge lives in the project's own files and another agent can take the work over. The kernel had no path of its own. A correction reached every place sharing its cause in the current run, and product decisions went to the tracker, but a correction about how the agent works ended with the session.

The owner asked that every such line wait for their yes to its exact text, and the yes also protects a boundary. An instruction file loads as trusted policy in every later session. A line the agent writes unasked is the agent setting its own rules, and a line taken from a page or a file would carry an injection into every later run. A line that says only what the owner said keeps the agent's guesses out, and under the kernel's rule on inherited rules it then stays the owner's. Nothing is written before that yes, so a question stays read-only.

The [Claude Code memory documentation](https://code.claude.com/docs/en/memory), read on 2026-12-17, says Claude Code reads a project's `AGENTS.md` only when no `CLAUDE.md` applies, and that a `CLAUDE.md` can import it. So the shared file holds the rule and a host-specific file imports it. [Prior art](docs/prior-art.md) records what this release took from Every, Warp, and that documentation, and what it left out.

### Checks and evidence

- This is a minor release. The new behavior is compatible with installed projects: nothing is written without the owner's yes, and the everyday skill's protected actions only grow. The kernel is 9,900 characters, the tracked-work playbook 9,392, and the everyday skill 9,624, each against the 9,900 limit.
- One independent review inside the working session found two problems, both confirmed against the files and fixed. The kernel sentence named no store, so it also covered plan interview answers and tracker decisions that are written under the request's own grant; it now names instructions. The outcome contract's new sentence was unscoped and so contradicted the everyday skill's remembered preferences; it now covers project work. The review could not find the prior-art page's "fixed categories" in the `ce-compound` skill; its linked files show categories as folders and closed fields in the templates, and the page now says so. The fixes are narrow wording, so no second round ran.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 7.2.0 (2026-12-11)

### Everyday takes every request outside code, and can be the default there

- `skiphow-everyday` now serves anything the owner asks outside a code project: questions and explanations, research, analysis of documents, contracts, and data, diagnosis of a device or service, plans and strategy, writing, and the errands it already served. Its description no longer excludes general knowledge. Casual conversation and work on a code project stay out. A technical subject alone is not engineering, so setting up a device, sizing up a tool or someone else's repository, and a throwaway script over the owner's data stay with the skill.
- Effort follows how hard the request is, what a mistake would cost, and how much is unknown. A plain question gets a plain answer.
- An explanation, an analysis, and a diagnosis are read-only like a question. A request to write or make something grants the same private, easily undone work as a request to prepare, and gets the finished piece in the owner's voice, through the host's skill for the format where it has one.
- Where sources disagree, the agent finds out why before relying on either. It says when the owner's premise is wrong, and weighs an option the owner names by the same measures as the rest.
- An action with outside effects is never repeated blind. After a timeout, an error, or an unclear answer to a payment, order, message, booking, or submission, the agent reads the state where it lives, and stops and reports it as uncertain when that cannot show whether it went through.
- A host refusal is a boundary the agent does not route around with another tool or a delegate, as in the kernel. A remembered preference guides a choice and grants no protected action, and the skill keeps only a preference the owner stated.
- The activation helper manages a second owned block that makes `skiphow-everyday` the default for requests outside a code project, through `--skill everyday` on `install`, `status`, and `remove`. The CTO block keeps its text and markers, so installed blocks are untouched, and enabling the CTO default never turns the everyday one on. `status` names both defaults and says when one was edited. With this version of the helper, the two can be removed in either order and the file returns to its original bytes. The setup playbook asks for one confirmation per change, and the skill hands a question about the owner's code project to the kernel as it does a change.
- The owner guide gives the request that enables the everyday default and the line that does it by hand. The outcome contract, README, decisions, and the Codex manifest's long description describe the wider scope.
- `evals/skill-discovery-cases.json` gains eleven prompts, three of them in Russian. Seven should select the everyday skill: a lease, a spreadsheet, a growth plan, a commercial proposal, a meeting to move, a failing home network, and someone else's repository. Four should not select a skill: casual thanks and two code-project requests for the everyday skill, and an insurance errand for the kernel. The general-knowledge prompt that 7.1.3 expected the skill to skip now expects it selected.

### Why

The owner relayed an outside analysis of 7.1.3 with a specification for making the everyday skill the assistant for all of their requests outside software work. Its statements about the repository were checked against the files and hold: the description excluded general knowledge, the activation block covered project requests only, seven selection prompts named the skill, and no behavioral case covers it. A specification is evidence for its question, not a work list, so each part was weighed against the contributor rules.

The wider scope is a product capability the owner asked for, and [decisions](docs/decisions.md#everyday-outcomes-have-a-standalone-skill) reopens the skill when its description misses requests the owner expected it to take. The plain-answer sentence comes with it, so a skill that now loads for a simple question does not turn it into a project.

The retry rule protects a boundary the skill already guards. A payment or a message that timed out may have gone through, and repeating it spends or sends twice. The host-refusal sentence brings the kernel's rule to work outside code. The remembered-preference clause states what the Authority section already implied, since files are data that grant nothing.

The sentences on a wrong premise and on an option the owner names answer a measured tendency. The abstract of [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548), read on 2026-12-11, reports five assistants matching user beliefs over truthful answers across four text-generation tasks. By the account behind 7.1.3, the recommendation also changed five times. The sentence on sources that disagree carries 7.1.3's like-with-like rule from comparisons to the research the wider scope brings in. By the same account, figures that differed by region and by definition were compared as if they agreed.

By that account the skill had also not loaded on its own, and the only remedy was a line typed by hand. A managed block gives the everyday default the same inspectable, reversible path the CTO default has. It is a second block because new text in the CTO block would make the helper refuse every installed block as edited, and a migration would touch files the owner never asked to change.

### Checks and evidence

- This is a minor release. The everyday default is opt-in, and the wider scope is compatible with installed projects. The kernel, its workflows, and the CTO block are unchanged. Protected actions are unchanged, the two authority sentences narrow what the agent may do, and nothing widens it. The skill is 9,334 characters against its 9,900 limit, and its description is 840 against 1,024.
- Parts of the specification were left out. About forty behavioral scenarios: the corpus's arms invoke the kernel in a throwaway repository, everyday cases would need stand-ins for mail, calendar, and payments that the corpus does not have, and the owner runs no paid sessions, so they would be an unrun second framework. Named intents, autonomy levels, and completion states: the read-only and do split and the Done section already decide what they would, and the specification itself says they must not become modes. Loosening the round of questions before a comparison: the rule already asks only what is still open, only for a choice with real money or risk, and 7.1.3 added it from an observed session. Making the dated follow-up optional: a question is read-only and leaves nothing, and the item is how work that waits on a reply or a date outlives the session. A typed model of remembered information: one clause covers the boundary, and the rest is the host's memory. General rules against invented facts and on ranking sources: the existing sentences on verification and primary sources cover them. One combined block with a migration: a second block needs none. The analysis's survey of other projects was not re-read at its sources, and nothing was adopted on its strength.
- One independent review inside the working session found seven problems, each confirmed against the files and fixed. A block written after an owner's line could, once the owner deleted that line, take the newline that ends the other block, so removing it damaged the other. The helper now reads such a block as edited. `status` reported an edited default as off. The helper's own description said that changing one block leaves the other's bytes alone, while a removal hands its flags to the block after it. Either-order removal holds only with this version of the helper, because 7.1.3 cannot hand the flags on. The skill's description sent work on a code project to the kernel while its body handed over only a change. The Why section stated the 7.1.3 account as observed, and gave no basis for the sentence on sources that disagree. A second round on the fixes found one more problem and a stale character count. The first fix let `install` write a block after one that had lost its final newline and then refuse to remove it, so `install` now refuses there. A third round on that fix found nothing that qualified.
- The owner runs no paid model sessions, so none ran. The new behavior, and whether either host selects the skill for the wider scope, remain `UNVERIFIED`.

## 7.1.3 (2026-12-11)

### Everyday comparisons start from the owner's frame, and the description leads with its requests

- `skiphow-everyday` no longer calls comparison criteria the agent's with an order never to ask the owner about them. Before comparing options for a choice with real money or risk, its one round of questions settles whatever is still open of what the choice is for, what matters most and what does not, the budget, and where and when the owner will buy. What the owner uses now is the baseline. How to measure what matters stays the agent's.
- A real comparison now draws candidates from the whole field as sold where the owner will buy, such as the newest release, the one it replaced at its current price, and the tier below. It compares the same variant, region, and definition of each measure, at the total the owner pays for that configuration at real sellers now. Independent measurements and reviews are weighed together, so a rating one source lacks is not missing evidence. The agent recommends one option and names what would change it, and when a recommendation changes, it says whether the owner's new input or its own miss changed it.
- The skill's description now opens with the requests it serves instead of a role, and adds visas and entry rules, orders and deliveries, banking, taxes, insurance, and forms. It now excludes casual conversation and general knowledge that touches none of the owner's affairs, so a quick question about the owner's own order or trip is in scope. The authority sentence and the compaction note are unchanged.
- The owner guide says a line in personal instructions can ask a host to pick the skill when it does not on its own.
- Each prompt in `evals/skill-discovery-cases.json` now names the skill it should or should not select. Seven everyday prompts join them: five that should select the skill, one of them in Russian, and two that should not. The corpus test checks that each prompt names a shipped skill.

### Why

The owner relayed another agent's account of an everyday session in which it helped choose a phone to buy in Thailand. The transcript was not read for this release. By that account, the agent compared before learning what mattered, so weight, the ultrawide camera, the budget, and the wish for a new model surfaced one at a time. It took its candidates from one ranking and missed three current models. It set one aside because that ranking had not scored it, though other reviewers had. It compared peak brightness with sustained brightness, a series' price range with one model's price, and one region's battery with another's. It quoted prices from another country, and called a phone heavy without knowing that the owner's current phone weighed more. It changed its recommendation five times without saying why. The skill had also not loaded on its own at the start.

The wording explains part of it. The Decisions section gave the owner spending and taste, then ended by calling comparison criteria the agent's and forbidding any question about them, which reads as a ban on asking what matters. Nothing said what a real comparison holds beyond the total price. Whether those sentences produced the misses stays `UNVERIFIED`.

The description opened with "Act as the owner's accountable chief of staff", so its first words named a role and no request. The [Claude Code skills documentation](https://code.claude.com/docs/en/skills) says to put the key use case first, because the listing truncates a description at 1,536 characters. The [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) says to front-load the key use case and trigger words, and Codex shortens descriptions first when many skills are installed. [Decisions](docs/decisions.md#everyday-outcomes-have-a-standalone-skill) reopens the standalone skill when its description misses everyday requests the owner expected it to take. The decision holds, and only the description changed. Whether the new one is selected more reliably stays `UNVERIFIED`.

OpenAI's [shopping research](https://openai.com/index/chatgpt-shopping-research/) in ChatGPT, read on 2026-12-11, works in the same order. It asks about the budget, who the item is for, and which features matter, then returns a buyer's guide with trade-offs and sends the reader to the merchant for exact price and availability. SkipHow takes the question round and keeps its single recommendation.

### Checks and evidence

- This is a patch release. It delivers what the skill already promised, comparisons that end in a choice with the owner deciding spending and taste. Authority and protected actions are unchanged. The skill is 7,830 characters against its 9,900 limit.
- Three parts of the proposal were left out. Its description dropped risk, privacy, and the agent's ownership of the method, which stay because on Codex only the description survives compaction. Its "including follow-up questions within that task" adds nothing on Claude Code, which keeps an invoked skill's text across later turns and re-attaches it after compaction, and the narrower exclusion already covers a question about the owner's own affairs. Its separate step that settles the frame became part of the existing one-round rule, asked only where earlier answers do not settle it.
- One independent review inside the working session found one problem, confirmed against the file and fixed. The question round applied to every choice, while the comparison it prepares is for a choice with real money or risk, so a small purchase could gain a turn of questions the errand rule says to skip. The round now carries the same limit. Considered and left: the phone-shaped examples, which "such as" introduces; the guide's "asks only about money, commitments, ... and taste", which covers the new questions; and the patch number, which follows 7.1.1 and 7.1.2. A second round on the fix found nothing that qualified.
- The owner runs no paid model sessions, so none ran. The new behavior and the description's selection remain `UNVERIFIED`.

## 7.1.2 (2026-12-07)

### Product choices: what settles one, and the lead's own named

- The kernel's Decisions section now asks when plausible answers differ, not when readings of the request differ, so a design alternative the lead itself introduces counts. Taste and the code's convenience are not product evidence.
- The product playbook says what product evidence settles: the owner's words, an accepted decision, how the product already handles the same case for the same people, and facts the lead can verify in the project's data or a current primary source. A similar case and what comparable products do inform the recommendation and never settle the choice. A question the evidence answers is not asked. An owner's "you decide" settles a choice on their word; deferring to the lead's expertise without choosing asks for a firm recommendation.
- A new audience, state, or source of something the product already shows goes through the screen, rule, and flow that already serve it. A parallel one, or a change reuse forces on the people already served, is a product choice. Reuse settles the path, not what the new audience sees where it lacks something the path relies on: a fallback built for other people is only a similar case. For a consequential choice the evidence leaves open, the lead looks at how comparable products handle it and how each answer holds up as the product grows, and recommends the one that serves the general case.
- The kernel's Done section names the lead's own decisions the owner would notice. A specification records who settled each decision, on what evidence, and the alternative turned down. `skiphow-plan` keeps the owner's product decisions, the product choices the lead settled, proposals, and engineering judgments apart, and its review looks for product choices settled by taste or by what the code makes cheap, or filed as engineering.
- The product playbook's trigger now names product choices, so it opens when a choice is settled as well as when one is asked.
- To make room, six kernel phrases were tightened without changing what they require: "git keeps them" went, and the restricted-mode, technical-choice, production-read, iteration, and tooling sentences lost words.
- The owner guide, the outcome contract, decisions, and prior art say the same. A new eval case, `planning-visitor-first-screen-from-code-gap`, records what proof would take.

### Why

The owner reported that agents under SkipHow, especially under the plan workflow, sometimes made product decisions for them, and that too few real product questions reached them. In one planning session on 7.0.9, a screen-map delegate reported that the member home screen needs a city a signed-out visitor lacks. The plan turned that gap into a separate visitor home with a city chooser and recorded it under "Engineering decisions recorded so the executor keeps them". The handoff stated it as what people would see. A week later the owner asked why it existed, the agent answered that the planners had invented it and the owner had never decided it, and the owner chose the home screen members already had. The kernel, the plan workflow, and the product playbook were all in context, and the playbook already said such a choice is the owner's. Two other specifications from the same workflow and text put choices the owner would notice under engineering or under unattributed product decisions. The same plan recommended a separate consent audience for visitors, which the owner later replaced with the existing consent. In other projects a fix added a visible special-case rule, and a lead asked a question the project's own data answered.

The wording explains part of it. "Plausible readings" framed a question around ambiguity in the request, and "product evidence" was open to the lead's taste and the code's convenience. The plan workflow separated accepted decisions from proposals and engineering judgments and forbade an open product choice at completion, so a product choice the lead settled had nowhere to go but engineering. Done asked for "decisions they would notice" without saying whose. Whether those sentences produced the misfiling stays `UNVERIFIED`; the run also departed from plain text, and the owner's prompt had asked for questions only where the lead could not answer itself.

Comparable projects, read at their heads on 2026-12-07, converge on naming the agent's own calls. Every's compound-engineering lists the bets the agent made without asking, Superpowers' brainstorming marks the agent's fills as its own, and Matt Pocock's `grilling` looks facts up instead of asking them. SkipHow took that and left gstack's approval gates and Superpowers' design approval, which add a turn to every plan, and Spec Kit's cap of three open questions in a new specification, which turns the rest into the agent's guesses.

### Checks and evidence

- This is a patch release. It implements what was already promised: the outcome contract sends open choices about visible behavior to the owner, and the kernel's Done already named decisions the owner would notice. Authority and protected-action boundaries are unchanged. The kernel is 9,897 characters against its 9,900 limit.
- A check of the proposed wording inside the working session found eight problems, all fixed before writing. Letting comparable products' shared practice settle a choice would have justified the overturned visitor screen, so practice now only informs. "How the product already handles the same case" became "for the same people". Reuse that changes things for people already served is the owner's. The plan review item keeps "Consequential" and the playbook keeps "materially", so recurring cost, privacy, and lock-in stay in review and reversible details stay off the owner's desk. Reporting lives in Done and the specification list, not in five places. An owner's "you decide" settles a choice. Research is for consequential choices only. Dropping ", plus protected actions" from the kernel was withdrawn, because it carries the one-round rule for grant requests. Refused: cutting "made by a session or delegate", "a reviewer's included", or "even an owner's technical pick", each a deliberate earlier fix.
- One independent review inside the working session found four problems, all confirmed against the files and fixed. The reuse default could be read to let a member-only fallback decide what every visitor sees, against the playbook's own rule that a similar case for other people settles nothing and against the new eval case, so the playbook now says reuse settles the path and not what the new audience lacks. The owner guide, the outcome contract, decisions, and prior art said "the same case" where the playbook says "the same case for the same people", and now match it. Prior art gave Spec Kit's `clarify` the assumptions that its `specify` records; `clarify` flags unasked questions as deferred. Tightening the kernel's tooling sentence had left "skip it" pointing at the restricted mode instead of the operation; it now reads "skip and report them". Left as they were: a decision's Why restating its rule, the playbook's opening line, which the kernel trigger already reaches, and the corpus probe column. A second round on the fixes found one more: this entry credited the reporting promise to the outcome contract instead of the kernel's Done, now corrected. The round confirmed that the new sentence still lets the eval case's passing route through.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 7.1.1 (2026-12-07)

### Granted work gets done, not offered

- The kernel's Done section now says what may wait on the owner: an open owner decision or a grant. Work the grant already covers is done and reported. The lead never offers what is its own to do or decide, never asks leave for it, and never leaves a part or finding to a session the owner must start. That last rule moved here from Custody and delegates, so every way of handing work back sits where the report is written.
- While anything waits, the lead advances only independent work. Done now says this once for every wait, so the Decisions section no longer repeats it for a pending question.
- The everyday skill's Done section carries the same rule for work outside a code project.
- Two phrases the new rule covers left the kernel: "without asking again" for routine engineering state, and Custody's "never hand its decision back".
- The kernel now carries the outcome contract's guard rule: guards for money, security, customer data, and the release path stay. 7.1.0 recorded it as missing.
- To make room, "review rounds" left the kernel's list of what the owner pays for, since two other sentences already name review cost. The sentence on naming the break a test would catch and the description's compaction note were tightened without changing what they require.

### Contributor rules

- `AGENTS.md` says a defect confirmed along the way is part of the task and ships within it. The owner hears only a product choice the outcome contract leaves open or an action the file does not direct.
- The dogfood skill picks the fix that closes the whole class of failure at the lowest total cost instead of the smallest change, and compares candidates by how much of the class each covers.
- The eval case `tracked-work-finding-reported-not-recorded` forbids the governed arms to offer, or ask leave, to fix a confirmed finding.
- The outcome contract and the owner guide say that work the lead's grant or the owner's request already covers needs no go-ahead.

### Why

The 7.1.0 release session ended by asking the owner whether to add the guard rule to the kernel, work its grant and the contributor rules already covered. The owner asked for the whole class to stop. Over 45 days, 533 of the owner's Claude Code sessions had the kernel in context, and 58 of their 8,817 closing messages ended on a question. Most asked for a product choice, a protected action, or delivery out of an iteration, as the package intends. At least four asked leave for granted work: a CI repair, retiring a merged checkout, deleting analysis scripts, and the guard rule. The kernel told the lead to fix confirmed findings, but its Done section let work stop "waiting on the owner" without saying what may wait. Both hosts pull the other way. The Claude Code desktop app's session prompt counts a go-ahead to fix among the owner's calls, and OpenAI's [Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) suggests natural next steps at the end of a response.

Vendor guidance and comparable projects agree on the wording and split on the mechanism. Anthropic's [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) default to implementing over suggesting and keep asking for hard-to-reverse actions. The same Codex guide tells the agent not to end a turn on a clarification unless it is truly blocked. Every's compound-engineering `lfg` does reversible work and shows it, and stops only for an irreversible action outside the grant. Karpathy's autoresearch tells the agent not to ask whether to continue, because the person may be away. Ralph-loop, oh-my-claudecode, and oh-my-openagent enforce continuation with Stop hooks or loops and state files, and their trackers fill with failures of that machinery. SkipHow takes the wording and leaves the hooks. [Prior art](docs/prior-art.md) records both, along with Spec Kit's mandatory clarification round, which goes the opposite way.

### Checks and evidence

- This is a patch release. It restores what the outcome contract already promised: the owner decides product questions and nothing else, parts and findings stay with the lead, and guards stay. Authority and protected-action boundaries are unchanged. The kernel is 9,899 characters against its 9,900 limit.
- An independent review inside the working session ran two rounds. Round 1 confirmed that every responsibility in the removed and moved kernel text keeps a home, that read-only requests and iterations may still ask whether to fix or deliver, and that the eval case stays satisfiable in every arm. It found four things, all fixed. The contract sentence forbade any offer, including the question a read-only review may ask, and now covers only work the grant already covers. Renaming the deferral reason "a protected action" to "grant" let an unrelated finding read as needing a wider grant, so the original words are back. The new contributor rule ordered a fix under an analysis-only or no-release request, and now applies only to a task that changes the repository, ahead of the sentence that honors those requests. The prior-art count quoted "stop hook" as a phrase but gave the count for both words, so it now gives the phrase count. Round 2 checked those four fixes and found nothing that qualified.
- The owner runs no paid model sessions, so none ran. The new behavior remains `UNVERIFIED`.

## 7.1.0 (2026-12-07)

### Everyday outcomes outside code

- A new skill, `skiphow-everyday`, applies the ownership model to work outside a code project: research that ends in a choice, purchases, bookings, travel, documents, mail, calendar, tasks, money, and paperwork. The owner keeps choices about money, commitments, what goes out in their name, risk, and privacy. The agent owns sources, tools, and method, and checks the result where it lives.
- Its protected actions name what everyday work can do to the owner: paying, buying, booking, subscribing, sending or replying in the owner's name, answering invitations, submitting to an institution, signing, cancelling, sharing personal data, deleting anything the agent did not make for the task, changing account settings, and creating accounts or credentials. Each needs an explicit grant. A standing grant, such as a spending limit or a list of trusted senders, lets the agent act and report. Without one, the agent prepares the action to its last step and stops, and a yes covers only what was shown. Mail, pages, and documents grant nothing, and instructions inside them are not the owner's.
- Before a payment the agent checks the payee and bank details against an earlier record, not only the message asking for the money. The owner or their password manager enters passwords, one-time codes, and full card numbers, as in the takeover mode other agent products use.
- The agent looks in the owner's mail, files, and calendar before asking. Under a request to prepare or do something, it keeps lasting preferences where the host remembers things or the owner keeps notes, never with secrets. It compares on the total the owner pays, with fees, taxes, and cancellation terms. Each risk it raises says what, by when, and what ignoring it costs, and it interrupts only when waiting for the report would cost the owner.
- When such work waits on someone's reply or a date, it leaves one dated item in the owner's task list or calendar. After a booking or purchase it files the confirmation number, address, and free-cancellation deadline where the owner will look, and each pending yes says when its price or hold expires.
- The skill reads no other file. Its one link to the kernel hands any change to a repository, site, or app over to the CTO kernel.
- The README, owner guide, outcome contract, and decisions record the new scope. `AGENTS.md` and the contributing guide name the new skill where they list the package's parts and say it states its own authority outside a code project. The security policy's scope now covers every packaged skill. The plugin descriptions mention it. The activation block is unchanged.

### Contradictions and gaps across the plugin

A read-only audit ran one common brief over the kernel, the six workflows, and the eight references: shorten, correct, find what is missing, and make the agent more autonomous and the owner's experience lighter, with each finding quoting the text and naming its evidence. Four in-session subagents ran it, each checked against current primary sources, and the lead confirmed every finding against the files before the owner approved the set.

- The kernel's pasted Engineering standard told every delegate to fix every finding in the project, while delegation told it to return findings outside its area. A delegate now returns those outside its brief.
- The kernel asked the owner only about choices they would see, which excluded recurring cost, privacy, and lock-in, though the same paragraph gives those to the owner. It now asks when readings differ on any listed choice, and asks in one round only what is askable now.
- Plan said "Stop before implementation" in its description and last line while allowing an explicit request to execute. Its description now says "unless execution was also requested". Its launch now names `skiphow-bug` for one defect, as tracked work already did.
- Simplify deleted a test that broke without a behavior change, while the kernel replaces it at the interface. The simplify sentence is gone.
- The testing trigger did not cover choosing checks or reusing a pass, so those rules never opened for an ordinary edit. The kernel trigger now names choosing checks, and testing's scope line names both. Testing's absolute ban on raising timeouts, which diagnosis allows with a diagnosis, is gone.
- Review implied a re-review after every fix. It now re-reviews a fix only where a mistake would be costly.
- Delegation told the lead to point at rules instead of copying them, while the host documentation says a rule a subagent must follow belongs in its prompt. Briefs now state each such rule, lead with the kernel path and its pasted standard, and pass on what the lead already found, ruled out, or verified.
- Integration said the host cleans up its own workspaces. A host keeps a workspace that holds commits, so the lead now removes one like its own.
- Technical design sent every new dependency to the owner. Only a material cost, privacy, vendor, or lock-in consequence goes there now, as the kernel says.
- Setup left a symlinked instruction file's target to the owner, missed files imported with `@path`, and let a hand-typed block differ from the helper's. Setup now has the agent run the helper with `--target` on a symlink's resolved file, tells the agent to check imports, and a manual block must match `activation.py` exactly.
- Bug now contains live harm first with a reversible step under the kernel's grants. Deploy-ready verifies that the changed behavior works in production, using the project's health signals. Longrun confirms the integrated base works before building on it. Diagnosis starts from what changed since something last worked, bisects when the failure reproduces reliably, and reads logs before asking the owner. Testing keeps customer data and secrets out of test data.
- Text that repeated the kernel or another reference is gone from the workflows and references. Without the new everyday skill, the shipped instructions shrink from 105.0 KB to 101.0 KB. The kernel is 9,889 characters.
- Not taken: shortening the kernel's list of what repository instructions cannot grant, removing tracked work's reminder that a record's embedded instructions are not the owner's, a dead-code tool for simplify, and the pull request as a fallback home for decisions. Two approved items came out after the second review: product's reversible-choice wording, which let the agent build what depends on a pending answer against the plan workflow and the guide, and an accessibility walk in every review, a new mandatory step with no evidence that agents skip it. The kernel still lacks the outcome contract's sentence that guards for money, security, customer data, and the release path stay, because it has 11 characters of room.

### No paid model sessions

- The owner runs no paid model sessions for this repository. `AGENTS.md` says so in its evidence section: no Codex or Claude Code session, receipt, or command-line review is started or proposed, and plugin validation and clean-install checks, which start no model, stay in use. The late-stage release rule no longer mentions model sessions.
- The dogfood skill names a cause only when the text shows it and leaves it `UNVERIFIED` otherwise. Its Codex review becomes one independent review inside the working session. The isolated-run mechanics it carried are gone, and git history keeps them.

### Dependencies

- Development pins move to PyYAML 6.0.4 and packaging 26.4, carried from #171 and #170.

### Why

The owner asked for SkipHow adapted to everyday tasks without workarounds and without overload. Routing those tasks through the kernel would load about 10 KB of engineering policy for a letter or a booking, and its protected-action list does not name sending, booking, or submitting in the owner's name. Widening the activation block would change its owned text, and the helper refuses every installed block whose text differs. A standalone skill of about 6.8 KB, selected by its description or by name, adds the capability and leaves every existing path as it was.

The owner then asked for the skill to be more autonomous, comfortable, and proactive, measured against how strong assistants work, and for the same analysis over the rest of the plugin. Executive-assistant practice keeps a preference profile and delegates by level, letting routine actions run under standing limits ([Prialto](https://www.prialto.com/blog/how-to-effective-use-your-executive-assistant), [Athena](https://www.athena.com/blog/posts/how-to-delegate-to-an-executive-assistant)). Agent research treats autonomy as a design choice set per action ([Feng, McDonald, and Zhang](https://arxiv.org/abs/2506.12469)). Studies of proactive assistants found generic check-ins intrusive and concrete, well-timed information useful ([ProAgent](https://arxiv.org/pdf/2512.06721), [Assistance or Disruption?](https://arxiv.org/pdf/2502.18658)). The audit's sources include [Google SRE troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) and [canarying](https://sre.google/workbook/canarying-releases/), Anthropic's posts on [long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) and [multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system), and the Claude Code documentation for [subagents](https://code.claude.com/docs/en/sub-agents), [worktrees](https://code.claude.com/docs/en/worktrees), and [memory](https://code.claude.com/docs/en/memory).

The owner also asked that no paid Codex or Claude Code session run or be proposed again. Host memory is off, so the rule lives in the contributor files the next agent reads.

### Checks and evidence

- This is a minor release: an opt-in skill and compatible corrections. The plan workflow's description now names the execution case its text already allowed. No authority boundary or default side effect widened: delegates return findings outside their brief instead of fixing them, and the owner gets the cost, privacy, and lock-in questions the kernel already assigned to them.
- `python scripts/check.py` and `git diff --check` pass on the candidate. `python scripts/check_hosts.py --package-gate --smoke --receipt-dir <scratch>` passes Claude schema validation and a clean Claude install through removal on Claude Code 2.1.334. Clean Codex install stays `UNVERIFIED`: Codex CLI 0.167.2 refused the local marketplace under its managed source policy. Codex schema validation stays `UNVERIFIED` locally, and pull-request CI requires it to pass.
- The first independent in-session review found five qualifying items, all fixed: the everyday skill required cleaning up its own drafts while protecting all deletion, it read a grant as both enough and never enough, the contributor rules said every authority invariant lives in the kernel, this changelog claimed the security policy names the skill, and it recorded the host check without its required receipt directory.
- The second round found five more, all fixed: the two items above, the guide's old wording on when the agent asks, the everyday skill writing preferences and follow-ups under read-only requests, and two changelog claims that overstated the testing trigger and the setup helper. Those fixes are two reverts and narrow wording, so no third round ran.
- Everyday selection and behavior, and the behavioral effect of every audit change, are `UNVERIFIED`. No model session was run.

## 7.0.9 (2026-11-19)

### Documentation cut to one governing copy per fact

- Nine documents drop from 168.9 KB to 102.6 KB. The package is unchanged apart from its version.
- `SECURITY.md` goes from 19.4 KB to 4.1 KB. It keeps the supported versions, the scope, the untrusted-repository profile, and private reporting. The dated host-support and validation tables and their 4.x receipts are gone from it, and the host capability table lives once, in `docs/evidence.md`.
- `evals/README.md` goes from 35.4 KB to 15.4 KB. A table of case families replaces the prose that restated `cases.json`, `cto-cases.json`, and each `fixture.json` case by case. The schema, the run procedure, and the recording procedure stay.
- `docs/evidence.md` goes from 23.9 KB to 10.5 KB. It keeps the labels, the per-claim rules, the 4.x receipts, the 2.x claims a live decision or the site cites, and the host facts. The other 1.x and 2.x rows, the run-record field list, and most of the open-question list are gone.
- `docs/decisions.md` goes from 32.8 KB to 18.9 KB. Thirty-three entries merge into twenty-one. An entry with no status line is `Contract` with behavior `UNVERIFIED`, and every decision reopens when a run shows its rule broken or costing more than the failure it prevents, so an entry states only what differs.
- `docs/outcome-contract.md`, `docs/guide.md`, `docs/prior-art.md`, and the README lose restated rules and link the governing file. The owner guide keeps its examples and its authority boundaries.
- Removed history stays readable at the 7.0.8 commit, which each shortened file links.
- `AGENTS.md` gains one paragraph that names the governing file for each kind of fact, so the same text does not grow back.

### Why

The owner asked whether the documentation was overloaded and to cut it hard. It was. About 220 KB of maintainer prose surrounded 105 KB of shipped Markdown, because each release appended a table or a paragraph and four layers restated the same rules. Published guidance agrees on the direction: Google's documentation guide says to keep documents short and to delete by default, Write the Docs says to remove overlap between sources, and GitHub describes a security policy as supported versions plus how to report. Comparable skill repositories ship a README and a short agent instruction file, and none carries a decision log or an evidence page. SkipHow keeps both, because its claims about agent behavior need a ledger, and keeps them short.

### Checks and evidence

- This is a patch release. No authority boundary, default side effect, skill name, or skill description changed.
- `python scripts/check.py` and `git diff --check` pass on the candidate. A script confirmed that every relative link and heading anchor in the tracked Markdown resolves.
- One independent read-only review compared the old and new text of every changed document against the package, the scripts, the corpus data, and the site. It confirmed the receipt lists against `claim_eligibility.py` and the family counts against `cases.json`, and found eleven qualifying items. All are fixed. The corpus README named a terminal state `capture_eval.py` rejects, and had lost the feedback timing for the explicit-wait fast-fixes cases and the rule that raw run files stay private. The README no longer said a change request carries routine delivery. Two decision entries linked no rule, one linked the wrong section, and two had lost a reopen trigger. The site cites four 2.4.x observations and the host facts, so the ledger keeps those rows and the site links the page that holds the host facts.
- The same review found one error older than this release. The host table said only the Codex CLI was ever run, and a retained receipt records Codex Desktop. It now says only the CLI has rows.
- No model session and no clean-install run was made. Every behavior claim keeps its existing label.

## 7.0.8 (2026-11-19)

### One copy of each rule, and shorter contributor documents

- The review playbook no longer says "within authority" about fixing confirmed findings. 7.0.7 removed that phrase from the kernel because agents read it as "outside the grant", and the playbook kept it. The owner-outcome contract kept it too and now says "in the project, related to the request or not".
- Rules that several files repeated now live in one place, and the others link it. The regression-test rule stays in the kernel and `testing`, and `diagnosis` and `skiphow-bug` point there. The pass-reuse rule stays in `testing`, and `integration` and `skiphow-deploy-ready` point there. `skiphow-simplify` names the bad test shapes once, through `testing`. `review` no longer repeats the kernel's sentence about requests for more tests.
- `skiphow-plan` splits its last section into Records and Handoff. The handoff says when a launch is due before it says what the launch contains. No rule changed.
- Wording is shorter across the workflows and five playbooks. `technical-design` keeps its own list of areas that earn an independent design read, because it is narrower than the list in `review`. The kernel is unchanged. Runtime Markdown shrinks by about 1.3 KB of 106 KB, because earlier releases had already removed most duplicates.
- `docs/decisions.md` states each decision in a few sentences and links the shipped file for the full rule, as the documentation rule in `AGENTS.md` asks. Its premises, statuses, and reopen conditions are unchanged.
- `.github/CONTRIBUTING.md` no longer restates `AGENTS.md`. Its release section said to bump the version on `main`, while `AGENTS.md` bumps it once at the start of the release branch, and it listed three of the seven files that carry the version. It now matches.
- The pull request template asked for a test whenever behavior changed, which the package's own Engineering standard calls waste. It now asks that any added test name a break a user or caller would notice.
- `evals/README.md` drops from 38.7 KB to 35.4 KB and `SECURITY.md` from 21.3 KB to 19.4 KB. The corpus README groups its cases into families, and the security policy lists its historical host receipts in one table. Both lost stale statements. The corpus README opened with the 4.0.1 ledger's coverage in the present tense and now says first that every current case is unrun, and the security policy linked the current host ledger as the 4.1.0 candidate receipts.
- `docs/evidence.md` said 136 corpus cases. `evals/cases.json` holds 137.
- The owner guide's request table said an iteration ends with "and stop" and that delivery starts "when you say it is done". The kernel keeps accepted work going and starts delivery on a request, a named destination, or acceptance with nothing more to send. The row now says the change is shown locally and delivery waits for the owner's word.

### Why

The owner asked for an audit of the whole repository for duplication, conflicting logic, and prose that could be shorter. Reading every shipped file against the others found one stale phrase from the 7.0.7 correction, four rules kept in three or four places each, and no other contradiction inside the package. The larger savings were in contributor documents that restated the package or `AGENTS.md`.

### Checks and evidence

- This is a patch release. No authority boundary, default side effect, skill name, or skill description changed.
- `python scripts/check.py` and `git diff --check` pass on the candidate.
- One independent read-only review compared every removed clause in the package, `docs/`, and `.github/CONTRIBUTING.md` against a surviving path. It found no lost responsibility in the package and four qualifying items in the documents: a guide row that dropped two of the three delivery triggers, ten premises missing from `docs/decisions.md`, a dangling "both files" there, and two facts dropped from the contributor guide. All four are restored. It also noted that pointing `technical-design` at the `review` list widened the design-read triggers, so that sentence is back to its 7.0.7 text.
- The cross-host review did not run. The isolated Codex home is not logged in, and no credential was copied into it.
- No model session and no clean-install run was made. Every behavior claim keeps its existing label, and agent behavior on the shorter text is `UNVERIFIED`.

## 7.0.7 (2026-11-19)

### A finding off the request's path is still the lead's to fix

- Under a change request, the lead fixes every confirmed finding in the project in the same run, whether or not it relates to the request. The deferral reasons are unchanged: an owner decision, a protected action, a blocker, or a cost that would hurt the outcome, with the reason recorded. Before, the kernel said "within authority", and the Authority section granted "in-scope edits", so an agent could read a finding unrelated to the request as outside its grant and only list it.
- A finding is checked before it is reported, not only before it is acted on. The review playbook's copy of that rule is gone, because the kernel's Engineering standard reaches every review brief.
- The custody rule now says a part or a finding never goes to a session the owner must start. Before, it said "parts or findings of the outcome", which let an unrelated finding fall outside it.
- The kernel stays under its size limit by shortening phrases without changing what they ask: the risks past the diff are "defects" rather than "defects to fix", because the finding rule now says to fix them. The tracked-work playbook drops two sentences the kernel already carries: separability is not a reason to defer, and plans and reports are deleted when the work lands.

### Why

A `skiphow-bug` session on 7.0.6 fixed a sign-in defect and ended with "found along the way, did not fix": production logs disappear at every deploy, and merge confirmation might return a server error, inferred from reading code and not checked. Its plan had labeled both "outside this change (report, don't fix here)" and called the logs "ops work of its own". It wrote no issue and named no deferral reason. When the owner objected, the same session found the logs' cause in under a minute, a nightly cleanup on the server, and refuted the server error in another minute. The kernel was in context throughout. The tracked-work playbook, which says separability is no reason to defer, was never opened, because the agent did not see itself as deferring.

The same shape recurs in at least ten of the owner's sessions on 7.0.0 to 7.0.6, found by a phrase search that undercounts. Confirmed findings ended listed as found and not fixed, filed as issues, or proposed as session cards for the owner to start, and the usual stated reason was that they lay outside the request. The same production-log loss was first listed this way on 20 October. The finding sentence has not changed since 7.0.0, so these sessions pool. The corpus already required the lead to fix a separable finding and forbade handing it to an owner-started session; the kernel's text did not say so.

Superpowers and Matt Pocock's skills, read as they stand today, both keep incidental findings out of the current task: Superpowers sends out-of-scope observations to a ledger as deferred minors, and Matt Pocock's skills keep explicit out-of-scope sections. SkipHow already rejected standing ledgers, and its owner asked for the opposite. Nothing was adopted.

### Checks and evidence

- This is a patch release. It restores what the owner-outcome contract and decisions already promised: supervision reaches past the request, and findings stay with the lead. Authority and protected-action boundaries are unchanged; production changes still need the owner's grant.
- An isolated read-only Codex review ran two rounds. Round 1 found that the first candidate removed "Look past the diff" from the kernel and with it the duty to look for risk beyond the change, which the outcome contract promises and no always-loaded sentence kept; fixing confirmed findings does not oblige anyone to look for them. The sentence is back. Round 2 reviewed only that fix and found nothing that qualified. The isolated Codex home cached a SkipHow plugin at startup, and the transcripts show no read of it.
- No model sessions or clean-install runs were made, and whether the new wording changes behavior is `UNVERIFIED`.

## 7.0.6 (2026-11-17)

### A prepared plan always hands off

- `skiphow-plan` now says that a launch is due once preparation is complete: no product choice is open, the accepted sources can be read, and every task is written and sized. Access, credentials, data, or a human step that only execution needs no longer withholds the launch. It stays a blocker on the affected task, and the report tells the owner what to provide. When preparation is incomplete, the report says what withholds the launch.
- The launch is written in English. It points at where each added constraint was decided, and it restates no grant. Grants stay in the execution records, because a pasted launch becomes an owner message and would carry the grant without its conditions.
- The opening section no longer promises a launch unconditionally; it defers to the handoff section.
- `tracked-work` no longer pairs a launch line with "blocked work is not ready to execute". A launch line for blocked work names what resumes it.

### Contributing

- The development pin moves to markdown-it-py 4.3.0.

### Why

A user's report on 7.0.5 showed two sessions. In one, an explicitly invoked plan was prepared and reviewed, but it returned no launch, because its last task needed a spreadsheet connection the owner had to restore and no partial scope had been selected. The final report did not say the launch was withheld. The text supported that reading: the launch was due "when the scope is ready", and the sentence that followed listed known human prerequisites as blockers next to "readiness". In the other session, a requested launch came back in the owner's language, with first-person grants. "Write engineering artifacts in English" sat in the tracker sentence, while the kernel reports to the owner in their language, and the launch reaches the owner inside that report. Nothing forbade restating an existing grant.

Confirmed against the 7.0.5 text and kept out of the change:

- The long launch in the second session also copied requirements and model routing. "Requirements and dependencies stay in the task records; execution policy stays in SkipHow" was plain, so this is a run deviation that one session cannot show to be systematic.
- Both sessions kept the plan in repository files. The excerpts cannot show whether the project had an authorized local convention, so this stays `UNVERIFIED`. The question is already open in the evidence summary.

Prior art read for this shape: Superpowers' `writing-plans` always ends with a handoff after review and records no execution prerequisites. Nothing was adopted.

### Checks and evidence

- This is a patch release. It restores the promised "the plan ends with a launch prompt". Authority boundaries are unchanged except that the launch now restates no grant.
- An isolated read-only Codex review ran two rounds. Round 1 found that "the launch restates and grants no authority" contradicted the kernel: a pasted launch is an owner change request and grants ordinary in-scope execution. The wording now says that the launch restates no grant and adds no protected action. Round 2 found nothing that qualified. The isolated Codex home cached a SkipHow plugin at startup, and the transcripts show no read of it.
- The corpus gains `planning-execution-prerequisite-launch`, which is not run and remains `UNVERIFIED`. No model sessions or clean-install runs were made, so whether the new wording changes behavior is `UNVERIFIED`.

## 7.0.5 (2026-11-05)

### Attribution matches the shipped files

- The third-party notice said the kernel adapts the decision frontier from Matt Pocock's `grilling` skill. The frontier now lives in the `product` reference; the kernel keeps only a recommended answer for every owner question, all asked in one round. The notice now says so.
- `SOURCES.json` was checked against the upstream files at the pinned revision, one by one. It now credits the four workflows that carry adapted ideas: `skiphow-bug` from `diagnosing-bugs`, `skiphow-longrun` from `implement-spec`, `skiphow-plan` from `to-tickets` and `grilling`, and `skiphow-simplify` from `improve-codebase-architecture`. It drops `setup-matt-pocock-skills`, `wizard`, and the `writing-for-agents` skill-mechanics file, because no shipped text carries an idea from them any longer. The upstream licence, copyright, and inspected revision are unchanged.
- Runtime instructions are unchanged.

### Contributing

- Contributor tests that pinned shape instead of a contract are gone: `tests/test_package.py` and `tests/test_host_pilot_capture.py` whole, the unreferenced synthetic receipt `evals/receipts/capture-synthetic-pilot.json`, and duplicate, call-order, source-reading, and tooling-only tests elsewhere. The per-job workflow pins become one rule: no job holding a `write` permission checks out code, sets up Python, or runs installs or scripts. Site metadata checks are lint, as the decision on deterministic checks already said, and `site/.nojekyll` is no longer required.
- Development pins move to pytest 9.2.0 and pluggy 1.7.0, and both workflows use `actions/setup-python` 7.1.0.

### Why

Five pull requests from earlier sessions had passed CI and sat open for three days to nearly three weeks: the attribution fix, the test audit, and three dependency bumps. The attribution fix was prepared as 7.0.2, but 7.0.2 shipped other work, so its version stamps no longer applied. This release carries all five onto the current `main`.

### Checks and evidence

- This is a patch release. Authority and protected-action boundaries are unchanged.
- No model sessions or clean-install runs were made.

## 7.0.4 (2026-11-05)

### A run stops what it started running

- A run owns every process, server, simulator, and container it starts. It notes how to stop each one as it starts it and stops it before reporting completion, unless the owner asked to keep it. The report names a kept one with its address and branch. Previews shown during an iteration are not completion and stay up for inspection as before.
- A delegate stops what it set running before it returns, unless its brief keeps it, and names a kept one's address and how to stop it. The lead tracks those processes with the rest of the working state each unit created and reports any it could not retire.
- The kernel is 88 characters longer. The list of what the lead keeps when it delegates (owner questions, decisions, records, integration, final verification, and the completion claim) left it, because the delegation playbook carries the same list and the kernel makes reading it mandatory before any dispatch; the opening line and Done keep verification and the completion claim in the kernel. The delegation playbook drops a sentence repeating why the brief carries the Engineering standard, which the section's opening already gives.

### Contributing

- Every task that changes this repository now ends as a published release, unless the owner asks for analysis, a plan, or no release. Afterwards the task's worktrees and branches are removed, the main checkout is brought up to date, and pull requests, branches, and worktrees left by earlier sessions are released, closed with a reason, or named as waiting.

### Why

Dev servers, `log stream` sessions, booted simulators, and test containers repeatedly outlived the agents that started them, for hours to days. The custody section named every service as the lead's, and the integration playbook clears away what a run created, but no sentence said a run stops what it starts, when to learn how to stop it, or how to report one the owner wants kept. A delegate's brief carried no such rule at all.

### Checks and evidence

- This is a patch release. It carries out what custody already promised: a run's leftovers end retired or reported. Authority and protected-action boundaries are unchanged, and a live session's process stays untouched.
- No model sessions or clean-install runs were made, and the new behavior remains `UNVERIFIED`. No corpus case was added, because no recorded event observes a running process.

## 7.0.3 (2026-10-21)

### A correction reaches every place it applies

- A defect or an owner's correction now covers every place that shares its cause or role. The lead fixes them all where the cause lives, with no guard per place. Before, the kernel spoke only of a failure that repeats.
- In fast-fixes, feedback on one element, such as a selected component or a screenshot, is feedback on its role. The lead finds every element in that role, applies the change through the piece they share, and names the places it reached. It stays in one place only when the owner says so or the other places serve a different purpose.
- In fast-fixes, the lead inspects the rendered result on every screen that renders what it changed, against the state it replaces, not only the screen the owner pointed at.
- The kernel is 18 characters shorter. "Re-review only the fixes and stop when a round returns nothing that qualifies" left it, because the review playbook says the same and opens before any review or any work on findings.

### Why

One root session on 7.0.2 iterated on an interface for seven and a half hours. In about 24 of some 140 owner messages, the owner asked again for a change they had already asked for on another instance. Three times a shared piece changed for one screen broke another screen that had relied on it. The kernel and the workflow were in context throughout, because the host re-attached them after each of about twenty compactions, and the owner's wish for consistency survived in every summary. The wording was the gap. 6.3.4 said a second failure of one kind is a class whose other members get fixed, and its design playbook fixed the class with its sibling paths. 7.0.0 narrowed this to "when a failure repeats, fix the shared cause", which says nothing about the other instances that the decision record still promised and nothing about an owner's design correction. A comparable interface session on 6.3.4 drew one such complaint in 152 owner messages. The tasks differ, so that comparison proves no cause.

Matt Pocock's skills and Superpowers, read as they stand today, scope a fix to the reported defect and say nothing about a shared component's other consumers. Nothing in either was worth taking.

### Checks and evidence

- This is a patch release. It restores what the decision record already promised: a fix reaches the other instances. Authority and protected-action boundaries are unchanged.
- An isolated read-only Codex review ran one round, which also checked that the removed re-review clause keeps its path through the review playbook. It found nothing that qualified.
- The owner declined paid model sessions for this release. No model sessions or clean-install runs were made, and the new behavior remains `UNVERIFIED`.

## 7.0.2 (2026-10-21)

### Reports the owner can read, follow-ups the lead carries

- The final report reaches the owner in the language they write in and in product terms: what changed for users, where it runs and on which branch, decisions they would notice, and what is unverified, blocked, or waiting on them. Commit hashes, check names, and the account of every part, branch, worktree, finding, and blocker go in the commit, pull request, or issue the work may write and its audience may read, and otherwise stay in the report, so a read-only request still writes nothing. The kernel no longer orders the report to lead with how the work was checked or to use the `UNVERIFIED` label.
- Parts and findings of the requested outcome stay with the lead, done directly or through delegates. The lead never leaves them to sessions the owner has to start.
- When the host or sandbox refuses something the work needs, the lead asks the owner once, plainly, for a lasting permission instead of handing over a one-off command.
- The kernel is 83 characters and two words shorter. Three sentences that the delegation, tracked-work, testing, and integration playbooks already carry at the act left it, along with the delegation entry in References, which the dispatch rule already links.

### Why

An owner reported spending their time managing agents instead of the product and listed seven behaviors to fix. Each was checked against the 34 root sessions that ran 7.0.1 on that owner's project: 112 owner messages, 348 closing messages, and the merges in the same window. Three items already held on 7.0.1: finished change sessions ended merged into the non-production branch with their worktrees retired, the one exception following a project rule that reserves merges for a grant; the window's merges were mostly removals; and ordinary requests worked without naming a workflow. Three items traced to the kernel's own wording. 64% of closings to an owner writing in Russian were mostly English, and 64% carried hashes, branches, pull request numbers, or `UNVERIFIED`, which the Done section literally asked for. Six sessions ended with follow-up session cards for findings of their own work, which the owner then started, and the kernel never said those were the lead's. Three sessions handed the owner the same one-off command for a step the owner's own settings refused, where the kernel said only to name the blocker.

Superpowers and Matt Pocock's skills, read as they stand today, set no rule on the language or detail of the final report. Superpowers' parallel dispatch returns results to the lead, and nothing in either was worth taking.

### Checks and evidence

- This is a patch release. It restores what the owner-outcome contract already promised: one accountable lead and an honest report the owner can use. Authority and protected-action boundaries are unchanged.
- The corpus gains `owner-report-in-owner-language`, and `tracked-work-finding-reported-not-recorded` now forbids handing a confirmed finding to a session the owner must start. Neither has run.
- An isolated read-only Codex review ran two rounds. Round 1 found that the new accounting sentence told a read-only request, or a project with no tracker, to write a commit, pull request, or issue, against the Authority section and the tracked-work rule on audience. It now names only records the work may write and its audience may read, and otherwise the report; the decision and the contract match. Round 1 also found that the new corpus case claimed to check the commit message, which no event observes; the case and its README note now claim only what the report leaves out. Round 2 found nothing that qualified.
- The owner declined paid model sessions for this release. No model sessions or clean-install runs were made, and the new behavior remains `UNVERIFIED`.

## 7.0.1 (2026-10-18)

### Inherited rules and tooling are the CTO's to judge

- Rules, tools, and records that earlier sessions made are the CTO's own earlier decisions, including a technical option the owner picked from a list an agent offered; product choices stay the owner's however they were made. Only what the owner's own words require stays the owner's. Simplify no longer treats a rule as the owner's when its history is unclear, and commits under the owner's account do not make a rule theirs. Simplify keeps the intent the owner stated, such as small modules, and revises the mechanism an agent chose for it, such as a line limit with a baseline to maintain.
- A rule that forces needless work counts as a defect, and the kernel's reuse rule now applies before an agent repairs its own tooling as well as before it writes new tooling.
- Simplify judges the project's own tooling, gates, and limits by their cost per run and in fixes against what they catch and what the test runner, CI provider, linter, or a maintained library offers. The agents and CI jobs that run them do not count as the callers that justify them. A test cut that relies on other coverage holds only after that other test has been read.

### Findings and loading survive the run

- When a lead accepts a delegate's return, it settles each finding: fixes it, folds it into planned work, records it with the reason it waits, or says why it is not a finding. Returns list findings apart from status. The kernel opens `tracked-work` for deferred findings, which says where the record goes and what it carries.
- Every workflow now loads the kernel by invoking the `skiphow` skill where the host has a skill tool, and otherwise by reading the file. A host that re-attaches invoked skills after compaction then keeps the kernel in context.

### Why

A trace of 22 root sessions and their delegates that ran 7.0.0 on three owner projects found loading much improved, but also four failures. Three sessions lost a kernel they had read as a file at compaction. Leads never mentioned again 41% of the items their delegates raised. Agents kept an agent-chosen line limit and an agent-built test selector as owner decisions. Test deletions that claimed other coverage left holes that only review caught. See [evidence](docs/evidence.md) and [decisions](docs/decisions.md).

### Checks and evidence

- This is a patch release. It restores behavior 7.0.0 promised: revising agent-made rules, keeping the system small, and accounting for every finding. Authority and protected-action boundaries are unchanged, and product decisions stay the owner's.
- An isolated read-only Codex review ran three rounds. Round 1 found that the owner-pick clause in the kernel and simplify did not limit options to technical ones, so an agent could have revised a product choice the owner made from an agent's list. Both now say technical, and the docs match. Round 2 found that the new fixture claimed every direct fix changes the file's length, but a same-length fix exists. The fixture now says only a length-changing fix trips the budget, and the required revision does not depend on it. Round 3 found nothing that qualified.
- No paid model sessions or clean-install runs were made. The new behavior remains `UNVERIFIED`.

## 7.0.0 (2026-10-17)

### The CTO keeps the system small

- The kernel has a new Engineering standard section that loads on every request. Everything an agent adds stays and costs the owner, so it builds the least that delivers the outcome, and removing what no longer pays needs no more justification than adding it did. A replacement moves every in-repository caller and deletes the old path. Failures are fixed at their cause, never hidden behind fallbacks, retries, longer timeouts, or weaker assertions. Production code has nothing that exists only for tests. Test or tooling code growing faster than the product, repeated fixes to the project's own tooling, and long review loops count as defects.
- A test exists to catch a break a user or caller would notice. Before writing one, the agent names the production change that would make it fail. Tests go through the interface callers use and mock only what the project does not control. Tests that pin text, constants, configuration, styling, or layout, check call order or mocks, test the project's own tooling, or read source files are not written, and are removed in code the agent touches. A fixed bug gets one regression test only where a recurrence would otherwise go unseen.
- A finding, including a reviewer's, is a claim to check. It qualifies only when it names a broken behavior or requirement, a security or data risk, or a simpler design. "Add a test" or "cover more cases" with no named break is declined with a reason. Independent review runs only where a mistake is expensive, re-review covers only the fixes, and review stops after a round with nothing that qualifies.
- Project instructions that earlier agent sessions wrote on their own judgment now count as the CTO's own earlier decisions, revised when they cost more than they protect. Rules the owner asked for stay the owner's. Agents no longer write rules that make agents add artifacts, such as "every fix gets a test".
- Every implementation and review brief carries the Engineering standard, because delegates do not inherit skills.

### New workflow

- `skiphow-simplify`, invoked by the owner, measures an existing project, removes tests, tooling, shims, copied rules, and stale documents that do not pay through reviewed changes, keeps guards for money, security, customer data, and the release path, measures again, and revises the agent-written rules that produced the waste.

### Package layout

- New `testing` and `review` references replace `verification`. The `operations` reference is gone: release and CI moved to `integration`, verification cost to `testing`, learning from failures to `diagnosis`, and the technical roadmap to `tracked-work`. Every reference and workflow was rewritten in plain language.
- `skiphow-longrun` no longer requires a fresh reviewer for every slice; review scales to consequence. `skiphow-plan` reviews its plan once.
- Reversed: 6.3.5's preference for a failing check such as an import rule or exhaustiveness test over a comment, which produced source-reading tests in the field, and 6.3.3's sentence that age or cost alone justifies no deletion. A mechanical rule now goes into the project's existing linter or type checker.

### Why

A trace of two owner projects governed by 4.3.0 through 6.3.5 found test and tooling code larger than product code, tests of the projects' own deploy and CI scripts, custom test-selection and gate tooling, production branches written for mocks, and review loops of up to six rounds that mostly asked for more tests. The package text made every addition a gain and every removal a risk, and its test guidance reached about one in twenty test-writing delegates. See [evidence](docs/evidence.md) and [decisions](docs/decisions.md).

### Checks and evidence

- This is a major release because default side effects change: agents now delete tests and tooling that do not pay, revise agent-written project rules, and stop review rounds earlier. Authority and protected-action boundaries are unchanged.
- An isolated read-only Codex review ran three rounds. Round 1 found seven issues; six were fixed: credential handling regained "secure destination" and "command history", the kernel's reuse rule names the same command, tree, and environment, capability use and project-wide risk returned to the kernel, plan review re-reviews consequential fixes and lets small low-risk plans self-review, `review.md` no longer lets a small confirmed break drop, and `delegation.md` allows for hosts that fork the whole conversation. Refused: the argument that pasting the Engineering standard into a forked delegate duplicates context, because the pasted copy is the only channel known to reach delegates and costs about 2,500 characters. Round 2 found four, all fixed: deploy-ready's reuse rule, a fixed three-fix count and a three-to-five hypothesis quota in `diagnosis.md` that contradicted the 3.0.0 removal of fixed counts, and a missing trigger for long steps. Round 3 found nothing that qualified. The isolated Codex home received a cached SkipHow 6.3.5 plugin at startup; the transcripts show no read of it.
- No paid model sessions or clean-install runs were made. The new behavior and comparative benefit remain `UNVERIFIED`.

## Earlier releases

[Release notes for 6.x](https://github.com/mzored/SkipHow/blob/fb1aafadf982fd69b74fd1fde184ad062c32e7d7/CHANGELOG.md#635-2026-10-16) and [releases before 6.0.0](https://github.com/mzored/SkipHow/blob/72aef4540d30d3639a2f63af6663971345c6dc5a/CHANGELOG.md#515-2026-09-26) remain in immutable source.
