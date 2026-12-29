# Current decisions

SkipHow's live decisions under the [owner-outcome contract](outcome-contract.md). The shipped files state each rule, and each entry links the one that carries it. This page keeps what those files cannot show: the observation behind the rule and what would reopen it.

How to read an entry:

- An entry with no status line is `Contract` with behavior `UNVERIFIED`. The shipped text encodes it, and no retained run has tested that text. `Deterministic` means a check proves it on every run. `Observed` means a retained run showed it, and [evidence](evidence.md) holds the receipt.
- Every decision reopens when a run shows its rule broken, or costing more than the failure it prevents. An entry lists only its other triggers.
- Earlier text is context to weigh, never a veto. The [page as of 7.0.8](https://github.com/mzored/SkipHow/blob/90cfdbbbf2a354973ede4d716853ce62886e2c6b/docs/decisions.md) states all 33 earlier entries at full length, with each one's list of failure signs. The [table as of 7.0.1](https://github.com/mzored/SkipHow/blob/2f72c7f218f29db20421eddce6d280e0d6f52045/docs/decisions.md) keeps each row's version history, and the [older narratives](https://github.com/mzored/SkipHow/blob/72aef4540d30d3639a2f63af6663971345c6dc5a/docs/decisions.md) keep the rest.

## Authority and the owner

### Authority comes from the owner, and a grant sets what travels

Rule in [kernel, Authority](../plugins/skiphow/skills/skiphow/SKILL.md#authority).

**Why.** Anyone can plant a file in a repository, and hosts load instruction files at their own precedence, so location proves no trust. A record the owner points at authorizes its outcome and nothing more. Invoking the plan workflow requests records, and automatic selection grants nothing. Preparation and production are separate grants, and local combination grants no publication. The workflow settles what may travel, not how often, so the lead batches accepted results.

**Reopens when.** A host ships enforced provenance.

### The owner decides product questions and reads product reports

Rule in [kernel, Decisions](../plugins/skiphow/skills/skiphow/SKILL.md#decisions) and [Done](../plugins/skiphow/skills/skiphow/SKILL.md#done), with what settles a choice in [product](../plugins/skiphow/skills/skiphow/references/product.md#what-the-evidence-settles).

**Why.** Keeping the owner out of engineering is the boundary this product exists to hold, and keeping product choices with the owner is its other side. Three specifications from one planning workflow filed choices the owner would notice under engineering or under unattributed product decisions, because the workflow had no place for a choice the lead settled. One was a separate first screen for signed-out visitors, made to fill a gap in the code, which the owner replaced a week later with the screen members already had. In other projects a fix added a visible special-case rule, and a lead asked a question the project's own data answered. Taste and the code's convenience therefore settle nothing, facts and the product's handling of the same case for the same people settle what they point at, and the lead names the choices it made. An owner who writes no code reads reports to decide what to look at next. Accounting they cannot use costs them attention every turn, and a later agent or reviewer needs it in the project's records. Several checkouts of one project answer on the same default address, so a shown result names its branch and address. A one-off workaround for a standing host refusal comes back on every run that meets it, so the owner gets one request for a lasting permission.

**Reopens when.** An owner asks for the technical options or detail they no longer see, finds the named choices noise, or is asked about a choice that a fact or the product's handling of the same case for the same people settled.

### The lead fixes confirmed findings across the project and keeps every part

Rule in [kernel, Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard), [Done](../plugins/skiphow/skills/skiphow/SKILL.md#done), and [review](../plugins/skiphow/skills/skiphow/references/review.md#receiving-findings).

**Why.** A narrow pass can leave material risk or recurring cost elsewhere. An earlier rule to resolve every feasible finding, with no bar on what counted, turned reviewer requests for more tests and guards into code every round in two governed projects. Field sessions left confirmed findings listed but unfixed, filed, or carded for the owner because they lay outside the request, and one went unrepaired for a month. A session the owner has to start makes the owner the coordinator this product exists to replace, and its result never returns to the lead. A closing offer does the same in one line. Both hosts invite one: a Claude Code host prompt counts a go-ahead to fix among the owner's calls, and OpenAI's Codex prompting guide suggests next steps at the end of a response. Governed sessions then asked leave for a CI repair, for retiring a merged checkout, and for deleting analysis scripts, all work their grant covered, while the kernel's open "waiting on the owner" let the question pass as a stop.

**Reopens when.** A delegate fan-out costs more than the owner-started session it replaced, or a host makes owner-visible sessions report back to the lead.

### The owner is never asked for what the lead can find or fix

Rule in [kernel, Authority](../plugins/skiphow/skills/skiphow/SKILL.md#authority), [Decisions](../plugins/skiphow/skills/skiphow/SKILL.md#decisions), [Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard), [Custody](../plugins/skiphow/skills/skiphow/SKILL.md#custody-and-delegates), and [Done](../plugins/skiphow/skills/skiphow/SKILL.md#done), [tracked work](../plugins/skiphow/skills/skiphow/references/tracked-work.md#reconciling-project-state), and for work outside code in [everyday](../plugins/skiphow/skills/skiphow-everyday/SKILL.md#decisions).

**Why.** Two field sessions on 7.2.0 ended in questions the owner said a CTO would never ask. Asked whether a local gateway still worked, one lead found that an open browser session held a slot meant for heavy work, and closed with whether to fix it. The kernel kept answer, status, and diagnosis requests read-only, and the 7.1.1 review had confirmed that such requests may still ask whether to fix, so the question followed the text. The owner chose that a bug or a security or data risk confirmed in the project is fixed through the normal path under any request, and that saying change nothing keeps a request read-only. Unfinished work is not a bug, so a status request still resumes nothing, and a plan request stays read-only, since its subject is often the very bug the owner wants planned before anyone changes it. In the other session, the everyday skill met a sign-in on the owner's online accounting service and asked the owner when the current plan was paid until, though the owner's mail and bookkeeping were within reach. The owner had answered such questions with "look yourself", and the next session asked again. The everyday skill limited questions to choices without saying who finds facts, and nothing said a sign-in calls for access rather than for the fact. A fact the owner supplies ends with the session, while access granted once, such as a sign-in in the browser the agent uses, serves every later agent. A scan of the owner's 201 sessions from 2026-12-07 to 2026-12-17, most still on 7.0.x and 7.1.x, then found 131 owner replies that showed a question was unnecessary: technical choices, facts in the project's own data, go-ahead to fix, clean up, deliver, or start the next part, and steps the agent handed the owner though it could take them. The Claude desktop prompt counts a go-ahead to fix, commit, or push as the owner's call and offers a closing question with buttons, and an integration sentence told the lead to show a change and say what delivery would add whenever it read as either iteration or delivery; two iteration sessions running it repeated a push offer eleven and about twenty-seven times while the owner kept sending feedback. The kernel now names facts as the lead's, says a closing question is no exception to offering, and keeps every step the lead can take with the lead. Asked next whether leftovers, unneeded code, and simpler designs a question turns up should go the same way as bugs, the owner chose that they should. Only a plan and a request to change nothing stay read-only; every other request acts on the findings, leftovers, and wrong records it confirms, and a status request still resumes no unfinished work.

**Reopens when.** The owner finds fixes or cleanup under a question unwelcome or costly, such a fix collides with a live session's lane, or access granted for one fact reaches further than the owner meant.

### What the owner says is true is checked, and what they want is not

Rule in [kernel, Decisions](../plugins/skiphow/skills/skiphow/SKILL.md#decisions), and for work outside code in [everyday](../plugins/skiphow/skills/skiphow-everyday/SKILL.md#doing-the-work).

**Why.** The everyday skill told the agent to say when the owner's premise is wrong, which works only once the error is visible. The owner reported that an agent took "my legs are strong" as given and built a training program without leg work. The kernel had no rule at all: it called a delegate's or reviewer's finding a claim to check and said nothing of the owner's own statements of fact. In a governed session on 7.0.9, a stock count listed two products on separate lines, the agent asked the owner whether they were the same, the owner said yes, and the agent pointed one product's production recipe at the other's stock. Eight days later the owner said they had been wrong. No sale had used the recipe yet. In two other projects the owner asked the agent not to take their word for it. The kernel's rule asks for a harmless path rather than one that holds either way, because in code the second reads as a call for fallbacks the Engineering standard forbids.

**Reopens when.** The owner finds the checks noise or slow on small requests, an agent asks for proof of a goal, taste, or decision, or an unconfirmed claim turns into code for both cases.

### An owner's correction becomes one line at its cause, which every later agent reads, on the owner's yes

Rule in [kernel, Decisions](../plugins/skiphow/skills/skiphow/SKILL.md#decisions), [kernel, Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard), and [tracked work](../plugins/skiphow/skills/skiphow/references/tracked-work.md#owner-corrections), and for work outside code in [everyday](../plugins/skiphow/skills/skiphow-everyday/SKILL.md#when-the-owner-corrects-you).

**Why.** The owner asked that what they correct or explain once need not be said again. The kernel had no path for it: a correction reached every place sharing its cause in the current run, and product decisions went to the tracker, but a correction about how the agent works ended with the session. The owner keeps host memory off on purpose, so that a project's knowledge lives in its own files and any agent can take the work over, and memory one host keeps per repository reaches neither another host nor that host's delegates. Claude Code reads a project's `AGENTS.md` only when no `CLAUDE.md` applies, so the shared file holds the rule and a host-specific file imports it. An instruction file loads as trusted policy in every later session. A line the agent writes there unasked is the agent setting its own rules, and a line taken from a page or a file would carry an injection into every run, so the owner approves the exact line. A line that adds no requirement of the agent's own keeps its guesses out, and it then stays the owner's under the rule on inherited rules. A repeated correction shows the earlier line never reached the session. The rule keeps two earlier refusals: no typed model of remembered information, left out of 7.2.0, and no write under a read-only request, removed in 7.1.0, since nothing is written before the owner's yes.

Until 9.1.0 the line said only what the owner said, which recorded the case they named. The owner then asked that a problem be fixed for the general case rather than where it showed, and reported two failures in their own skills: agents wrote them as lists of specific cases, and a skill rewritten shorter, as principles, lost the concrete criteria that had made it work. Anthropic's [context engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) names the same pair, brittle case logic and vague high-level guidance, as the two failure modes of a prompt, and prefers a few canonical examples to a list of edge cases. The [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) paper measured the second when a model rewrote its accumulated context whole: on AppWorld, 18,282 tokens became 122 in one step and accuracy fell from 66.7 to 57.1, below the 63.7 of no adaptation, while itemized updates in place kept the detail. This repository lost rules the same way: compressing the root to a self-imposed budget dropped a step for six releases until 1.8.0, the 5.0.1 kernel cut dropped nine rules and narrowed seven more before an invariant review against the previous release caught them, and the 8.0.3 cut lost two more before review. So the line states the owner's rule at the cause its cases share, keeps its concrete criteria and, where it carries meaning, one real case, changes the line it refines, and a shorter or more general version is compared with the old text. Anthropic's [skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) tests a changed skill on real tasks with a fresh instance. A repeated correction is where a line already failed once, so there a fresh agent redoes the part the line governs, briefed with the original request but not the correction and with the line where the next agent would meet it, and stops once the behavior shows or fails. It runs only where that part has no effect outside a throwaway workspace, or outside code only read-only, so the check can neither push, send, nor spend.

**Reopens when.** The owner finds the proposed lines noise or wants them written without asking, a line stated at its cause binds cases the owner did not mean, fresh-agent redos cost more than the repeats they prevent, instruction files grow past what agents follow, a host offers memory that every agent and host reads, or the everyday skill's remembered preferences and these lines come to disagree.

## Kernel and package shape

### One kernel holds every project invariant, and workflows and playbooks hold method

The `skiphow` kernel governs every request about the current project and fits one host tool view. Optional workflows link it by relative path: bug, plan, longrun, deploy-ready, fast-fixes, and simplify. Outcomes outside a code project follow the standalone everyday skill below. Method lives in the playbook whose trigger names the act. The kernel's one point-of-use duty is to read `delegation` and set each delegate's route before dispatch.

**Why.** Correct behavior must not depend on opening an optional file. A topic list gets a playbook opened less reliably than an obligation phrased against the act. A link is not enforced loading, and a file reaches context whole only when it fits one tool view. After compaction Claude Code re-attaches the first 5,000 tokens of each invoked skill, from a 25,000-token budget filled by the most recently invoked skills first, and SkipHow prose runs about 3.4 characters per token, so [`check.py`](../scripts/check.py) caps raw characters at 15,000. One successful shell read shows 30,000 characters on Claude Code and about 40,000 on Codex with a catalogued model, and the Read tool and skill invocation show the whole file. Two paths show less and are accepted costs, each marking what it cut. A failing shell read on Claude Code keeps about 10,000 characters, head and tail, and only 6 of 830 recorded shell reads of SkipHow files failed. Codex with a model outside its catalog keeps 10,000 bytes of any command's output. The earlier 9,900 cap was sized for that failing path, and a kernel kept at it turned every addition into a hunt for equal text to cut: one session wrote eight throwaway scripts to fit 159 characters.

**Status.** `Deterministic` for package shape, kernel links, and the size limit. A non-blocking lint flags any skill file, the kernel included, within 300 characters of it. `Observed`: the dispatch duty opened `delegation` before the first dispatch where a topic list did not. Workflow loading `UNVERIFIED`.

**Reopens when.** A host offers a stronger dependency mechanism, Claude Code re-attaches less than 5,000 tokens of an invoked skill, a successful read on either host with a catalogued model shows less than the cap, or failing reads of skill files become common.

### Governed sessions reopen the kernel after compaction

Rule in each workflow's opening paragraph, for example [bug](../plugins/skiphow/skills/skiphow-bug/SKILL.md), and in [kernel, References](../plugins/skiphow/skills/skiphow/SKILL.md#references).

**Why.** Codex keeps no package text across compaction. Claude Code re-attaches an invoked skill, up to its first 5,000 tokens, and keeps nothing of a skill read as a file. Three Claude sessions that read the kernel as a file lost it after compaction and never re-read it. Three that invoked the skill had it re-attached each time.

### Host-native execution, and one owned instruction block

SkipHow ships no hook, service, or custom worker. Each default is one owned, reversible block in the trusted user instruction file the host reads, one for the CTO kernel and a separate opt-in one for the everyday skill, managed by [`activation.py`](../plugins/skiphow/skills/skiphow/scripts/activation.py) and the [setup playbook](../plugins/skiphow/skills/skiphow/references/setup.md). Explicit invocation is the fallback.

**Why.** Duplicated runtime state adds cost, and a new component needs host schema, safety, and compatibility checks. Host documentation establishes instruction loading, not correct selection, and a block in a shadowed or unread file configures nothing. Codex reads a non-empty `AGENTS.override.md` over `AGENTS.md` in `CODEX_HOME`, and Claude Code reads `CLAUDE.md` and unconditional `rules/` under `CLAUDE_CONFIG_DIR`. The helper resolves the file the same way and reports configured, available, and loaded apart.

**Status.** `Deterministic` for the package shape and the helper. `Observed` once each for Codex loading from `AGENTS.md` and from `AGENTS.override.md`. Claude loading `UNVERIFIED`, because an isolated Claude profile cannot log in. A comparison with a `SessionStart` hook and an `@import` is specified and not run.

**Reopens when.** A host changes discovery order, a controlled check shows a binding is needed to preserve an outcome, or another mechanism passes the whole enable, disable, upgrade, and uninstall lifecycle.

## Engineering standard

### The kernel carries an engineering standard

Rule in [kernel, Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard). Every implementation and review brief pastes it.

**Why.** Two governed projects grew test and tooling code past product code, built custom selectors and gates, and kept shims and copied rules. The earlier package text made each addition a gain and each removal a risk. Test and design guidance in references reached about one in twenty test-writing delegates, because delegates do not inherit skills and briefs did not carry it. Advice to enforce ownership with failing checks, such as import-rule or exhaustiveness tests, produced source-reading tests in the field, so the linter or type checker enforces it.

**Reopens when.** Sessions still add pin tests, source-reading tests, custom selectors, or three or more review rounds on ordinary changes, or a run drops a guard for money, security, or data.

### Inherited rules and tooling are the lead's to judge

Rule in [kernel, Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard). Only what the owner's own words require stays the owner's.

**Why.** Agent rules such as "a recurring problem becomes a test", "every bug gets a regression test", and a coverage floor drove much of the growth, and the earlier package treated every repository instruction as owner procedure. Field agents trimmed code to fit an agent-chosen line limit, patched an agent-built test selector, and kept both as owner decisions because the owner picked from a menu and commits carried the owner's account. Provenance is the owner's words in messages, issues, or history, never commit authorship or an answer to an agent's technical menu.

### Fix every place that shares the cause or role

Rule in [kernel, Engineering standard](../plugins/skiphow/skills/skiphow/SKILL.md#engineering-standard), and for work outside code in [everyday](../plugins/skiphow/skills/skiphow-everyday/SKILL.md#when-the-owner-corrects-you).

**Why.** Per-instance fixes sent the owner hunting the next one. "Fix the class" was read in the field as "add a guard for the class", so the rule names the cause as the fix. A rule that spoke only of repeated failures left an owner's design correction to the one element they pointed at, and a shared piece changed for one screen broke others nobody looked at. The everyday skill reads no other file, and until 9.1.0 it kept only the lasting half of a correction, so a mistake outside code could be fixed in the one place the owner named.

### Design the journey and reuse maintained compositions

Rule in [product](../plugins/skiphow/skills/skiphow/references/product.md#designing-the-interaction) and [technical design](../plugins/skiphow/skills/skiphow/references/technical-design.md#reuse-before-custom-code).

**Why.** A planner loaded specialist guidance and required reuse, and the implementation still recreated part of an established composition. The package had described asking a product question, not designing the journey. Later plans designed a separate first screen and recommended a separate consent audience for signed-out visitors, and the owner replaced both with the ones members already had, so a new audience goes through the existing screen and rule by default. Hosts list capabilities differently and an executing host may lack the planner's plugins, so plans record design decisions apart from the capability that produced them.

## Workflows

### Simplify runs only on the owner's request

Rule in the [simplify workflow](../plugins/skiphow/skills/skiphow-simplify/SKILL.md).

**Why.** An owner's hand cleanup went too far before the guards came back. Field runs kept an agent-built selector until the owner questioned it, because the agents and jobs that run a tool are not the callers that justify it. Reviews found real holes in test deletions justified by coverage nobody had opened. The shared frontmatter cannot disable implicit selection, so the description limits it to an owner request.

### Plan prepares the whole scope as dispatchable tasks

Rule in the [plan workflow](../plugins/skiphow/skills/skiphow-plan/SKILL.md).

**Why.** A recorded question is not finished preparation, and a ready task does not authorize a smaller scope. Tasks that defer their own split leave a plan undispatchable, and a review of the specification alone lets them through. The owner selects this workflow for a dispatchable task set, so it sizes the whole accepted scope where ordinary delegation sizes only the next outcome. An access, credential, or human step that only execution needs stays a blocker on its task and does not withhold the launch. The launch restates no grant, because a pasted launch is an owner message.

### Everyday outcomes have a standalone skill

Rule in [skiphow-everyday](../plugins/skiphow/skills/skiphow-everyday/SKILL.md).

**Why.** The owner asked for the same split of decisions and work in daily tasks outside code, and then for every request outside code: questions, research, analysis, writing, and errands alike, so that they never pick a skill per request. The kernel cannot carry them. Most of its text, on branches, tests, worktrees, and custody, does not fit a booking or a letter, so loading it would spend context on rules that do not apply. Its protected actions are written for projects and do not name sending, booking, or submitting in the owner's name, so the skill states its own list. A skill that reads no other file also works where it is added alone. Its one link to the kernel hands code work over. Casual conversation stays out, since it has no outcome to own, and the skill keeps a plain question plain. The CTO activation block keeps its text and project scope, because new block text would make the helper refuse every installed block as edited. The everyday default is a second block with its own markers, which leaves installed blocks byte for byte, lets either default go alone, and is never turned on by enabling the other.

**Reopens when.** The description misses requests the owner expected it to take, or loading the skill for plain questions costs the owner more than it returns, or the skill and the kernel come to contradict each other on a shared boundary, or a host can load the kernel's authority section without the rest.

### Fast-fixes keeps live work moving, deploy-ready lands it

Rule in [fast-fixes](../plugins/skiphow/skills/skiphow-fast-fixes/SKILL.md) and [deploy-ready](../plugins/skiphow/skills/skiphow-deploy-ready/SKILL.md).

**Why.** The owner asked for live orchestration. An earlier fast-fixes required a browser and a worktree, stopped after every shown result, and deferred every test run.

## Delegation

### Delegates write only in verified isolation, at a chosen route

Rule in [kernel, Custody and delegates](../plugins/skiphow/skills/skiphow/SKILL.md#custody-and-delegates) and [delegation](../plugins/skiphow/skills/skiphow/references/delegation.md).

**Why.** One checkout has one index and branch, and a delegate's report of its own isolation is not proof. A delegate may not have this guidance in context, and nested delegates often inherit the route, so the brief is where fan-out is bounded. An unset control's default is often the parent's. No portable isolation or model-level interface exists, so unverifiable isolation takes the safe fallback.

**Status.** `Contract`. The motivating failures are `Observed`: five lanes writing one checkout, and a worktree that reported success into the shared tree.

**Reopens when.** A portable capability interface appears, a host makes isolation verifiable and default, or paired runs settle the routing cost question.

### Assignments are sized whole, and handoffs keep every finding

Rule in [delegation, The size of a unit](../plugins/skiphow/skills/skiphow/references/delegation.md#the-size-of-a-unit) and [What comes back](../plugins/skiphow/skills/skiphow/references/delegation.md#what-comes-back).

**Why.** In field sessions leads never mentioned again 51 of 124 items their delegates raised. A lead can read a return-size rule without passing it on, and a filter can succeed while the check fails. Checkout isolation leaves the stash, services, databases, ports, and output paths shared. A shared latest pointer can identify another lane's work, and a bare stash pop can take it.

## Delivery and verification

### All project engineering state is the lead's

Rule in [kernel, Custody and delegates](../plugins/skiphow/skills/skiphow/SKILL.md#custody-and-delegates) and [Done](../plugins/skiphow/skills/skiphow/SKILL.md#done), [integration, verifying the integrated state](../plugins/skiphow/skills/skiphow/references/integration.md#verifying-the-integrated-state), and [clearing away what the work created](../plugins/skiphow/skills/skiphow/references/integration.md#clearing-away-what-the-work-created).

**Why.** The owner writes no code and no third party does, so state reported as someone else's is false and hands a decision to the one person who cannot make it. Git recovers a deleted branch, and nothing recovers an uncommitted file, so retiring recoverable state is engineering and not material deletion. Liveness shows in moving changes, an open review, a live record, or a host-listed session, never in a name, a timestamp, or a running process alone. Dev servers, log streams, booted simulators, and test containers outlived the agents that started them for hours to days. Leaving every failed merge in place made a broken shared branch the default while diagnosis ran. Where a host job or the Git host already retired merged branches and worktrees, agents that removed them by hand repeated its work: across two field sessions, five manual cleanups, two of them denied by the host's permission classifier, and one command that deleted another pull request's remote branch.

**Reopens when.** A human-coded project comes under SkipHow, the owner asks for a retired branch or report-and-wait back, or an owner loses a running preview they needed.

### Reconcile project state before changing it

Rule in [tracked work](../plugins/skiphow/skills/skiphow/references/tracked-work.md#reconciling-project-state).

**Why.** Tracker state, branch names, merge status, and CI can each be stale or point at the wrong outcome, revision, or destination. A parallel registry would be one more claim to reconcile. Live Git, reviews, destinations, and revision-specific checks establish every transition in the current cases, so only an outcome-to-workspace link that cannot be rebuilt becomes durable.

**Status.** `Contract`, with `Deterministic` corpus validation.

**Reopens when.** Live evidence cannot recover a material transition, or the stored link proves insufficient for safe recovery.

### Verify the final state once and reuse the pass

Rule in [testing](../plugins/skiphow/skills/skiphow/references/testing.md#reusing-a-verification-record).

**Why.** Releases repeated equivalent gates, and one installed session did the same. Wording that blessed building test selection preceded custom selectors and queues in both governed projects. Suite size and speed alone show neither the cause of slowness nor adequate coverage.

## Evaluation and evidence

### Receipts prove model behavior, and checks protect contracts only

Rule in [`AGENTS.md`](../AGENTS.md#evidence).

**Why.** A green check proves no behavior, and receipt cost does not track what it settles. One pass spent $165 on a question four sessions under six dollars answered. A check that pinned a sentence or a topology froze editorial choices and protected nothing a host depends on.

**Status.** Policy, with `Deterministic` checks.

**Reopens when.** A host offers repository-preserving runs against an exact installed package with trustworthy receipts, or a host starts depending on a detail now treated as editorial.

### Oracles name outcomes, and labels belong to a claim

Rule in [evidence](evidence.md#what-an-observed-claim-must-retain). [`capture_eval.py`](../scripts/capture_eval.py) preflights each fixture against `evals/preflight.json` before model spend.

**Why.** An oracle once banned a binding the contract permits, and a prompt named a branch its fixture never created. One run cannot support eleven unrun scenarios or imply another host, activation arm, or trial. A per-run standard left every earlier observation unlabelled while the ledger quoted them. The per-claim rules were fixed before any new run and validated against retained captures.

**Status.** `Deterministic` in [`claim_eligibility.py`](../scripts/claim_eligibility.py) and the corpus tests. Suite behavior `UNVERIFIED`.

**Reopens when.** A scenario needs an outcome the registry or grader cannot express, a claim needs evidence no rule expresses, or a rule weakens what `Observed` means.

## Portability and privacy

### Runtime policy names no provider, and public receipts carry no private data

Rule in [the contributor rules](../AGENTS.md#portability-and-safety). The package carries no model IDs, cost tables, host tiers, dated host snapshots, or version-qualified host products. Public receipts exclude account quota and authentication metadata, known credential formats, private paths, raw host identifiers, and encoded home-derived directory names.

**Why.** Both hosts change model names and controls independently and faster than releases, and host metadata can be checked at use time. Literal path replacement once left account metadata in a retained trace, and no filter can certify arbitrary prose.

**Status.** `Deterministic`: model IDs are scanned on every run, and [`receipt_privacy.py`](../scripts/receipt_privacy.py) checks receipts.

**Reopens when.** A portable capability interface appears, a host version joins the public contract, a host adds a private field, or a receipt needs stronger privacy review.
