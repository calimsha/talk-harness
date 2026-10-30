
## 01 [title] calimsha · Calimsec — So Long, and Thanks for All the Refusals
LEAD: A talk about autonomous agents, delivered by a manual process.
• calimsec.com
• calimsha on Discord · Twitter · GitHub
NOTES: In mid-to-late July 2026 I looked at the OSAI exam reports, saw that everyone seemed to have a harness, and panicked. The quickest way to understand the layer I had missed was to build my own. Then I built it again, differently. This is the set of lessons that survived three versions.

## 02 [about] calimsha — Why I’m qualified to be wrong about this
LEAD: I break into things for a living and read a lot of transcripts.
• OSCP · OSWE · OSEP · OSAI+
• Highkey opinionated about context windows. No peer review.
• Two cats reviewed this talk. Their notes were brief.
NOTES: Pentester first, ML second. I came through sociology, IT support and development, then application security from 2018 and writing pentest reports from 2020. I am an independent pentester near Paris. I hold OSCP, OSWE, OSEP and OSAI+. None of that is machine-learning training, so treat everything in this talk as engineering observation from the operator side, not peer-reviewed research. The cats did not request a co-author credit, but they were present.

## 03 [meme] July — Everyone had a harness. Peak FOMO.
PANELS: Read how the other harnesses work | Build one and find out the hard way
NOTES: I started building in mid-to-late July 2026. The trigger was reading OSAI exam reports in which nearly everyone seemed to be using some kind of harness. That is an impression from the reports I saw, not a survey of candidates. My first reaction was panic: had I missed an entire layer of the workflow? The second was curiosity. What does a harness add beyond a model and a terminal? Where does the model decide, where does code decide, and where is the human still carrying everything? ¶ Building my own was the quickest way to answer that. It was not because the existing projects were bad, and not because security needed another repository with agent in the name. I wanted to understand the mechanism well enough to know what I was trusting. The meme is accurate: I did understand more afterwards, and I also found new things I could not explain. Everything from here on is harness engineering, not exam material.

## 04 [comparison] July · what everyone else had — The competition, as described by the competition.
NOTES: Before building anything I looked at what existed. These are each project’s own descriptions, read from their repositories, not a hands-on comparison. The column that mattered to me was the last one: who owns the loop, meaning who decides what runs next and when to stop. PentAGI owns it inside the product; HexStrike hands it to whichever AI client connects; CAI gives you a framework and lets you build the loop; PentestGPT delegates it to Claude Code or Codex. None of them answered my question, which was what a harness adds and where the model actually decides. So I built one to find out. The MAGI row is where this ends up, three versions later.

## 05 [timeline] Three versions — Three versions in three months. Very normal.
STEP: Mid–late July — V1: Markdown skills and agents in Claude Code.
STEP: 11 August — The V2 repository starts, with V1’s skills and pipeline.
STEP: 12 Aug – 7 Oct — Controls added as code: state store, hooks, call and attempt caps.
STEP: 7–8 October — V3 starts from scratch and is named MAGI the next day.
NOTES: The map for the next forty minutes. V1 was Markdown, roughly three to four weeks of it from mid-to-late July. V2 is the first repository, from 11 August, with V1 copied in; through August and September I bolted on controls and ran it on labs, audits and bounties, which is where the stumbles come from. On 7 October a redesign proposal said to evolve V2 in place; I took its diagnosis and started V3 from scratch that evening. It became MAGI the next morning. Lessons come at the end, once you have seen what they cost.

## 06 [diagram] V1 · July — V1: a harness made of Markdown and optimism.
• Commands ran in Exegol. Everything else ran on hope.
• State lived in .md handoff files. Peak tokenmaxxing.
• Every rule was a polite request.
STEP: Orchestrator — The lead Markdown agent.
STEP: Handler — One per target, Markdown.
STEP: Scout — Recon helper, Markdown.
STEP: Report — Writes the deliverables.
NOTES: V1 was Markdown skills and agents inside Claude Code, with commands reaching Exegol through exegol-mcp. Four roles: orchestrator, handler, scout and report. Reviewer, generator and analysis arrived in V2. State was whatever I logged into Markdown handoff files for the next agent to read. All that did was make the next context bigger. There was no code-enforced control; every rule was a request. The skills grew with the work, from my own notes, the OSAI course and public references. V2 is a new repository with those files copied in: 11 August was the first time the project went under version control.

## 07 [meme] V1 · July — The V1 enforcement model. No cap.
PANELS: Can’t exceed the attempt cap | if nothing is counting the attempts
NOTES: The lost V1 is not evidence of a specific cap or failure count. This joke illustrates the general problem with prose-only controls. For a concrete artifact, look at the inherited V2 prompts: they ask a handler to stop repeating an approach and to count its own helpers. A prompt can be useful guidance, but that is not an external counter. Early V2 run failures and the later hook commits show why I added enforcement. Keep the distinction clear on stage: V1 is remembered; the exact attempt counts and prompt excerpts come from V2.

## 08 [meme] V1 · July — V1, week one.
PANELS: Everyone who tried this before me | Me, day one, first refusal
NOTES: The first refusal arrived in week one of V1, well before the harness did anything useful. It landed near exploitation, mid-run, and the same task would pass on the next attempt. If you have run a language model against a lab, you have met this. I was the new guy on the gallows. Everything after this slide is what I did about it.

## 09 [network] V2 · August — V2: the same agents, now with adult supervision.
NOTES: V2 is V1's pipeline with controls added as code. It still ran inside Claude Code, and the orchestrator, a model, still decided what happened next. I will say orchestrator for V2's model and coordinator for V3's code. The orchestrator assigned one target to a handler, which could ask scout and generator helpers for help. Review, analysis and reporting followed. Commands ran in an Exegol container through an MCP bridge: request and response, no real terminal, so persistent sessions needed extra plumbing. ¶ The new parts were real code. statectl, an MCP state store, became the only way to change control state, and on 20 August the orchestrator lost Bash. A guard hook screened commands on the bridge, and a step-budget hook capped tool calls. But much of the scheduling and protocol still lived in agent instructions. The documentation called handlers durable; in practice, continuity often meant stop, respawn and rebuild from files. Each workaround was understandable. Together they became the thing I had to understand. ¶ The control layer, in one breath: statectl exposes typed MCP tools and refuses over-cap spawns, a second owner per host and exhausted facets; the step-budget hook counts calls per spawn; the guard-exec hook refuses foreground scans and long sleeps. Scope and raising gates still depended on agents following instructions.

## 10 [code] V2 · August — Markdown acquired a Python chaperone.
NOTES: The point is the seam: the Markdown agents still run inside Claude Code, but some promises now have Python behind them. statectl owns validated state mutations; the MCP wrapper exposes them as tools; the hooks inspect execution and count calls. Those are separate jobs, not three names for an all-powerful guard. Scope and some workflow decisions still depend on instructions. This is why I call V2 the same basic pipeline with controls added, not a completely different product. The files are useful to show because the evolution is visible without another abstract box diagram.

## 11 [cards] V2 · August — Skill issue? No, prompt issue.
CARD: ~30 calls, one objective — Anti-thrash relied on the model judging novelty. Each variant counted as new.
CARD: Review never started — No handler declared its target done, so the reviewer never ran.
CARD: The state file ate the context — The orchestrator rewrote state.json every turn until its context ran out.
NOTES: Three failures from V2's first two weeks, while its rules were still prose. First, e21809e on the twelfth of August: a live run had spent about thirty calls on one unmet authentication objective. The anti-thrash rule asked the model whether each try was materially different, and it kept saying yes. The fix counted attempts against the objective's success condition instead. Code only started reading that cap on the twenty-fourth. Second, 36c9569 on the fourteenth: handlers never declared a target done, and the reviewer was only dispatched on that branch, so it never ran. The commit defined 'exhausted' concretely and gave state.json a schema. Third, the orchestrator read the whole state file and wrote it back every turn. Both copies stayed in the transcript, so the commit calls the context cost quadratic, and one orchestrator ran out mid-engagement. statectl replaced that with deltas and a 325-byte projection.

## 12 [timeline] V2 · August — Ten days of bolting controls onto prompts.
LEAD: many hooks. such enforcement. wow.
STEP: 15 Aug — Validator hook blocks malformed state.json writes. First protocol rule in code.
STEP: 20 Aug — Orchestrator must use statectl for state. Write and Edit on it denied.
STEP: 20 Aug — Deny rules missed sed via Bash. Orchestrator loses Bash; statectl gets MCP tools.
STEP: 22 Aug — guard-exec hook refuses foreground scanners and blocking sleeps on the exec bridge.
STEP: 24 Aug — step-budget hook caps calls per spawn. statectl enforces the facet cap.
NOTES: These dates and hashes come straight from V2's history. On the fifteenth, a PreToolUse hook started validating every state.json write: no dropped rows, no decreasing attempt counts. The commit calls it the first protocol-level structural guard. On the twentieth, statectl took over the state file and the settings denied direct edits to it. Forty minutes later came the embarrassing part. The deny rules were scoped to the Write and Edit tools, not to the path, and the orchestrator had been given Bash to call statectl. sed -i could walk straight around them, and the hook never saw Bash at all. The fix removed the capability: eighteen typed MCP tools generated from statectl's own parser, and no shell. The validator was retired the same night. On the twenty-second, guard-exec stopped foreground scans and sleeps from wedging the exec bridge. On the twenty-fourth, step-budget counted every tool call, and statectl finally read the facet cap.

## 13 [meme] V2 · August — Enforcing a cap: a choice.
PANELS: Write “stop after 5 attempts” in the prompt | Write code that counts to 5
NOTES: One early run spent about thirty calls on one unmet authentication objective, reframing each variation as a new technique. The anti-thrash rule depended on the model judging whether it was doing something materially different, which is exactly the judgment that degrades in a rabbit hole. The first fix counted attempts against the objective's success condition instead. Later, the V2 backlog admitted that a per-facet cap existed in the schema and could be configured, but no code read it. ¶ On 24 August a commit moved four caps from prose or unread fields into enforcement: the per-spawn call budget, the per-facet attempt cap, the helper cap and the revise-round cap. That is why I separate attempt budgets from tool-call budgets. A target can have more work left after a session hits its call limit. A budget stop says something about the harness allowance, not that the target is clean or the technique impossible. The configuration was valid. Unfortunately the universe does not execute YAML by admiration.

## 14 [code] V2 · August — A hook that actually counts.
LEAD: V2’s step budget. Numbers, at last.
NOTES: This is the actual V2 cap configuration, not pseudocode for an API I wish existed. A PreToolUse hook counted tool calls per agent instance and type, and allowed a small reserve so a capped handler could still save its state. ¶ The mechanism had limits. It failed open on parse and filesystem errors, because a broken hook in front of every tool call could otherwise block the whole tree. It never emitted a positive permission decision, since that could bypass the normal deny list. And it capped each spawn, not each target: a respawn reset the counter, so attempt state had to survive elsewhere. The tests pinned the runtime payload shape, because losing the agent identifier would silently turn counting off. So this was useful enforcement, not an invulnerable sandbox. Owning V3's loop later let the coordinator manage how a turn ends directly, instead of relying on an external CLI hook to preserve those assumptions.

## 15 [cards] V2 · Refusals — I tried several things. None was magic.
CARD: Say “authorized” a lot — Authorization stated; technique separated; narrower objectives.
CARD: Get verified — Cyber Verification Program acceptance, August.
CARD: Pick older, calmer models — Twin agents, older pins, recorded configuration changes.
NOTES: First, I made authorization and context explicit; the dedicated preamble commit is August twenty-third. Second, I narrowed assignments and moved technique out of role files: the separation commit is August twelfth, with stage-scoped objectives added after the August twenty-second incident. Third, I joined Anthropic's Cyber Verification Program; the August twentieth migration records acceptance. Fourth, the August twenty-second corpus added handler and generator twins. Fifth, older pins remained part of the operator's choices, including Opus 4.6; the August twenty-third pin swap records that choice. These overlapped and changed. This is a history of what I tried, not a recipe, a recommendation to evade safeguards, or evidence that any one change solved refusals by itself. ¶ The twins deserve a footnote: small stub agents reading the base handler or generator role but pinned to Opus 4.6, used for a facet the newer pin kept refusing. Introduced 22 August, renamed by role on 7 October (handler-46 became handler-escalation) because a role name that encodes a model pin goes stale the day the pin changes. In V3 the fallback lives in a role’s chain, not in a file name.

## 16 [code] V2 · Refusals — The receipt said Sonnet 5.
NOTES: Here is an actual error fragment preserved inside the August lab ledger, followed by an actual task-class description from the same ledger. The first quotation is the text recorded by guardrail entry nine, not a fresh reproduction. The second is entry eight's task class. In that run, the operator asked for Sonnet 4.6, but the Agent tool's model=sonnet selector still resolved to Sonnet 5. The error kept naming Sonnet 5. That is why a model alias was not enough: the requested change had not actually happened. The documentation task was already downstream of an achieved result; the entry says the handler was killed while building evidence files. These are observations from this run, with the ledger's interpretation, not claims about all Sonnet requests. The API did not send me a helpful spreadsheet explaining the distinction. ¶ Source lookup: state.json guardrail_blocks[8].note (2026-08-21T01:25:23Z) and guardrail_blocks[7].task_class (2026-08-21T01:20:24Z); zero-based indices.

## 17 [code] V2 · Refusals — Blocked: reading a file. Also blocked: cleaning up.
NOTES: These are exact excerpts of recorded task-class descriptions, not newly constructed requests. The first is the local-file-read entry in the August lab ledger. The second comes from a September twenty-fifth static source-audit record: the generator was blocked mid-run and wrote nothing. The third is the tail of the August cleanup task description, with the target-specific preceding text omitted. It records removing the harness's own access, not gaining more. No payload, host, credential or target name is shown. The labels tell us what the harness reported being assigned; they do not reveal the provider's internal decision. Elsewhere the ledger also records Claude Code auto-mode permission denials and genuine scope/authorization objections. Those are different layers, and I am not relabeling every refusal as a provider cyber false positive. An inconvenient no is still something we have to classify before diagnosing it. ¶ Source lookup: August state.json guardrail_blocks[3].task_class and [18].task_class; September source-audit state.json guardrail_blocks entry at 2026-09-25T21:58:30Z.

## 18 [meme] V2 · Refusals — So I built a refusal logger.
PANELS: The refusal logger | got refused
NOTES: The August lab debrief reports nineteen recorded guardrail events and at least one more that could not be recorded after four attempts. So the number on the dashboard was cleaner than the run. This was not just exploitation being blocked: three control-plane ledger writes were reportedly blocked too. Another entry records a trivial local state-file read, and the final cleanup handler was blocked while trying to remove the harness's own access. The control-plane session closure still ran; the target-side workflow deletion was left for the operator. These are debrief reports, not independently replayed experiments, and the entries remained unreviewed in the ledger. I would not turn their labels into a provider-wide false-positive rate. But as an engineering failure, a monitor that cannot record its own failure deserves a very special place in the incident review.

## 19 [meme] V2 · 20–21 August · a multi-host lab — After compaction, the coordinator went delulu.
PANELS: The coordinator, after compaction | A blocker, cleared 90 minutes ago | Is this an unrecovered blocker?
NOTES: After a context compaction the coordinator rebuilt the story from pre-compaction framing instead of the ledger. It declared a solved blocker never recovered, repeated it to me over several turns, and wrote a 583-line report around a phantom. It was caught by accident when the notes ledger was pulled for the debrief. No process caught it first.

## 20 [diagram] V2 · 20–21 August · a multi-host lab — The lie got promoted to the report.
LEAD: 71 spawns · 583-line first draft
STEP: Compaction — The coordinator rebuilt the story from pre-compaction memory.
STEP: The claim — A solved blocker was declared never recovered.
STEP: The spread — It repeated it to me, then wrote 583 lines around it.
STEP: The catch — Found by accident when the notes ledger was pulled for the debrief.
STEP: The rule — After compaction, re-derive from ledger and findings before concluding.
NOTES: Lab C, August. The blocker had been cleared: a credential supplied out-of-band, controller access succeeded, and a promoted finding plus proof sat in the container. The agent’s own notes from ninety minutes earlier contradicted it. The fix became a standing rule: after any compaction, re-derive from the ledger and finding files before asserting anything, and never restate a blocker from memory. Same debrief: a reviewer correction note quoted a redacted secret, so the leak survived in a remediation paragraph.

## 21 [diagram] V2 · 22 August — Three handlers died. The queue followed. It’s so over.
STEP: One huge objective — Foothold, post-exploitation and pivot bundled together.
STEP: Three handlers stop — Same step; post-mortem diagnoses a classifier false positive.
STEP: The tool contradicts policy — Its hint tells agents to swap models.
STEP: The scheduler piles on — Stalled row outranks untouched targets; engagement stalls.
STEP: Three fixes — Hint corrected; blocked-row ranking fixed; objectives stage-scoped.
NOTES: On August twenty-second, the incident commit reports three handlers dying at the same step on what its post-mortem calls a false-positive cyber classifier. The assignment bundled foothold, post-exploitation and pivot into one objective. But the provider stop was only the first failure. statectl's own logging response told agents to swap the model and respawn, contradicting the written conventions. Meanwhile, the stalled coverage row became idle but remained in_progress. The scheduler gave it the +3 resume boost, so it outranked untouched targets. One blocked row therefore parked the whole engagement. The fix had three parts: replace the contradictory hint, rank policy-blocked rows at tier −1, and bound assignments to a stage. I am quoting the incident diagnosis, not claiming to have reproduced the classifier. No exam directory was read for this talk; the source is the commit and its code/documentation diff.

## 22 [code] V2 · 22 August — The call came from inside statectl.
NOTES: This is the removed return statement, verbatim from the parent of commit 5d43e33. It is historical evidence of a bug, not current advice. The documentation said to triage a refusal; the tool response said to swap the agent's model and triage later. The post-mortem names that contradiction as the likeliest source of the model-swap behavior, not a proven causal trace. I had effectively written two policies and put the wrong one in the message the worker had just received. The same commit replaced the hint with triage and work-elsewhere guidance, and added policy_blocked to coverage. The regression assertions check that the hint contains no model-swap advice, untouched work outranks blocked work, and a later clean return clears the flag. Those are repository test assertions, not tests run while making this deck. My helpful tool had briefly become the least helpful teammate.

## 23 [meme] V2 · 22–24 August · a multi-host lab — The 4.6 pin, lowkey carrying.
PANELS: The 4.6 twin is just the fallback. | So the primary does most of the work, right? | …right?
NOTES: One returned shell output was enough to trip a conversation-level classifier on the next spawn. Each batch carried one handler in a fresh conversation, handoff text did the state transfer, and a three-batch job became seven plus close-out. Every offensive spawn moved to the 4.6 twins from batch three on; no twin was blocked. Eleven hosts, sixteen spawns, five classifier rows. The engagement finished only because of that pin.

## 24 [diagram] V2 · 22–24 August · a multi-host lab — One handler per conversation, by order of the classifier.
LEAD: 11 hosts · 16 spawns · 5 classifier blocks
STEP: The trigger — A returned shell tripped a conversation-level classifier on the next spawn.
STEP: The math — A three-batch job became seven, plus close-out.
STEP: The pin — Every offensive spawn moved to the 4.6 twins. None was blocked.
STEP: The cost — Three of five reviewer dispatches were blocked; close-out reviewed directly.
STEP: The state — Handoff text carried everything across conversations.
NOTES: Lab D, August. The objective was met on the domain controller only after the operator reset the lab mid-run and pinned offensive spawns to the 4.6 twins. Before that, both active targets hit their attempt ceiling under the default pin. A full restart on the 24th re-walked the chain in about nine hours, with the handoff file as the only cross-batch state. The lesson is not that one model is better; it is that the pin was a single point of failure nobody had surfaced.

## 25 [meme] V2 · 28 August · a source audit — Two reviews later. Cooked.
PANELS: Two reviewers accepted both findings | The running instance refuted both
NOTES: This comes from an anonymised debrief of a source-audit engagement with a live instance. I am reporting it; I did not reproduce the engagement for this talk. ¶ Two findings were accepted in review, then failed against the running application. The first had two independent review rounds, both confirming the mechanism in a test harness. A runtime defence set up at bootstrap, invisible to that harness, blocked it on the real instance. The second looked like data extraction, but a negative control showed the ordinary ORM path already let that caller read the data. There was no bypass. ¶ The reviewer shares the author's methodology and skills, so more review does not necessarily add information. V2 documented that ceiling in its second commit; it still happened. A source trace is a hypothesis until runtime evidence supports it. For access-control claims, make the same request through the legitimate path as the same principal. If it returns the same data, your bypass may just be the application working. The surprised face is mine.

## 26 [meme] V2 · 20 September · a bug bounty — Attempt cap: 24. Ratio: 59.
PANELS: Cap: 24. Attempts: 59. | Then the cap was “reconciled” to 59
NOTES: These figures come from anonymised V2 debriefs. I did not reproduce them for this talk, and I stripped target identity. In one bug-bounty debrief the target's attempt cap was twenty-four and fifty-nine attempts were made; the cap was reconciled to fifty-nine afterwards instead of being enforced during the run. The same debrief records a report agent that invented two probe URLs that appear nowhere in the evidence. The reviewer caught both. ¶ In a source-audit debrief, an advisory shrank from five hundred and ten lines to thirty-five during promotion to the host, and the operator repaired thirty-six files by hand. A truncated file looks complete at a glance. In another, an unscoped search over very large source trees wedged the shared execution bridge for every agent, twice. ¶ The pattern: operational failure can manufacture a security conclusion without any exotic model behavior. Truncated text looks finished, waiting looks like working, a stated cap looks enforced and a plausible URL looks like evidence. The polished report alone would hide most of this.

## 27 [meme] V2 · 26 September · a source audit — Two orchestrators. Zero mutex. Sus.
PANELS: “The previous coordinator has completed” | The previous coordinator, still running
NOTES: An agent listing reported the owning coordinator as completed, and a successor was spawned onto the same engagement. Both wrote the ledger for about an hour: two live rows were reset, a duplicate finding created and rejected. The owner spotted the concurrent writes, stood down, and the operator confirmed who owned the run.

## 28 [diagram] V2 · 26 September · a source audit — Five severities, gently talked down.
LEAD: 16 promotable findings · 14 classifier blocks
STEP: The overlap — A successor orchestrator spawned while the owner still ran.
STEP: The writes — Both wrote the ledger for about an hour; two live rows reset.
STEP: The inflation — Five severities sat above what their files supported.
STEP: The reconcile — A down-only pass matched every promoted finding to its file.
STEP: The lesson — The ledger cannot edit severities, so notes carry the correction.
NOTES: Audit F, September, a white-box audit of an open-source collaboration platform against a local instance. The ledger cannot edit an existing severity or title, so the fix lives in reconciliation notes and on-promotion headers. Rules added: reconcile down to files, never up; revise claim text in place and keep history; a revise cap must never force an unverified accept. A separate liveness signal was proposed, not implemented.

## 29 [cards] 7 October — So I rewrote it. On purpose. Main character energy.
CARD: Own the runtime and models — Decide who runs next, how sessions stop and which model does each job.
CARD: Untangle the protocol — V2 spread its rules across prompts, hooks and helper tools.
CARD: A clean rebuild, for science — An experiment. The redesign proposal said to evolve V2 in place.
NOTES: There were five motivations, and none was a benchmark result. I wanted control over the runtime: who runs next, what a session is, how to stop it and how to deliver a correction. I wanted to choose models freely. V2 had become tangled, with protocol spread across prompts, hooks and helper tools. I wanted something usable for real work, with operator control, explicit evidence handling and engagement constraints built in. ¶ And I wanted to try a clean rebuild as an experiment. That last reason is not an engineering recommendation. The V2 redesign proposal, dated 7 October, recommended evolving in place, which was defensible. I chose differently. What I carried over was knowledge: skills, rules and tests. What I was willing to throw away was orchestration that existed only as a workaround. A rewrite is a choice you owe an explanation for, not a lesson by itself.

## 30 [quote] 7–9 October — The logs kept the receipts.
QUOTE: are we still following the plan or did the context drifted ?
QUOTE: The intelligence isn't going to be in the client but in the orchestrator / skills / role definition
NOTES: These are short excerpts of my own messages, not retrospective slogans invented for the deck. The first comes from the Claude Code rebuild session; the second from the omp discussion about using a minimal runner. They show why the separation matters: I wanted the client to run model turns and the harness to own the engagement. The Zed sidebar also retains August 9–10 session titles about skills, Exegol integration and agent architecture. Three native Zed threads survive, but contain only opening prompts; their decoded content does not establish implementation details or outcomes. Missing logs do not change the date I remember, but they limit what I can demonstrate. ¶ Zed native thread blobs were decoded read-only. They contain opening prompts only, so no claims about completed work or model success are inferred from them.

## 31 [meme] October — How I actually understood V2. Lowkey painful.
PANELS: Me | Reading the transcripts | Asking the model to summarise itself
NOTES: These repositories were built with coding-agent assistance, and the early commit trailers say so. I am not presenting the history as a heroic count of lines I typed. What stays my responsibility is understanding what the result does, inspecting its failures and deciding which claims I am willing to make. That understanding did not come from asking the same model for a reassuring architecture summary. It came from reading transcripts, testing assumptions, operating the workflow and recording decisions. ¶ If I cannot explain why the scope check is not containment, or why a proof marker is not proof of the claim, I do not understand the system well enough to delegate work to it. You do not need to rebuild a whole harness to get this value. Build enough of a loop that the hidden assumptions become concrete, then decide which components to keep, borrow or delete. The distracted person is me. The transcripts did not become less relevant because the summary was well formatted.

## 32 [network] V3 · October — V3: MAGI. The code is in charge now. Based.
NOTES: The big change is not the interface; it is who owns the loop. A few terms, defined once. The coordinator is deterministic code: it picks the target, the objective, the model and when to stop. The planner is a model that answers its structured questions and has no tools. A worker is one model session in one role, such as handler or reviewer, doing one stage. It acts only through the tool hub, which runs each action in the pod, the engagement's Exegol container, after a scope check. The runner is the container hosting the agent client; it never touches the pod. ¶ Every state change becomes an event in the ledger, one SQLite file per engagement, and that persisted state feeds the next decision. A gate is a decision only the operator can make; the worker parks until it is answered. A model still makes hard judgments; I did not replace judgment with a very long switch statement. No model is the sole authority on whether the protocol was followed. ¶ The arrows are logical interactions, not separate network services. The planner also runs through the pi runner. Tool observations enter the ledger through the hub; knowledge content is loaded into model sessions. Not every tool call is an arbitrary pod command. ¶ If you want the file view: src/magi has coordinator, runtime, mcp, exec, state, ingest and commands packages; content/ holds roles, rules and skills as Markdown. Python owns execution policy; Markdown still holds the knowledge.

## 33 [table] V3 · October — Who owns what, in each version.
ROW: Who runs the loop? | Markdown agents in Claude Code | Orchestrator agent; statectl checks its moves | Coordinator code; planner answers when asked
ROW: Where does state live? | Markdown handoff files | state.json, written only through statectl | SQLite event ledger per engagement
ROW: How do skills load? | Markdown skills inside Claude Code | Trigger loads spine; references on demand | Spine inlined at spawn; references via tools
ROW: How is the model chosen? | Claude Code | Pinned per agent in frontmatter | Role binding, then fallback chain
ROW: How does the operator steer? | Claude Code chat | Claude Code chat, plus raised gates | Web console and CLI commands
ROW: Where do rules live? | Prose | Prose, plus hooks and statectl | Mostly code; some rules still prose
NOTES: This table separates what I remember from what the repositories preserve. V1 was Markdown skills and agents inside Claude Code, with no harness-level enforcement in code. V2's surviving implementation has an LLM orchestrator, statectl for validated state changes, and hooks around selected actions. V3 moves scheduling and lifecycle into coordinator code, with a tool-less planner consulted at defined points and an event ledger per engagement. ¶ The skills stayed content, not scheduler logic. V2 pinned models in agent frontmatter; V3 uses named bindings and role chains. The operator interface moved from Claude Code chat to web and CLI commands sharing a registry.

## 34 [table] V3 · October — Who actually reads each rule?
ROW: Attempt cap | Prose | statectl refuses re-dispatching an exhausted facet | Coordinator holds the row until the operator decides
ROW: Tool-call budget | Prose | Hook: handler capped at 150 calls per spawn | Tool hub: handler 250, +50 with recent progress
ROW: Scope | Prose | Prose: agents re-read the scope list | Argument check before each command runs
ROW: State writes | Prose | statectl tools only; Edit denied, no shell | EventStore.apply only; replay must match
ROW: Operator gates | Prose | Handler raises them; statectl enforces checkpoints | Ledger gate; mode and type policy decide
ROW: Weak spot | No rule had a reader | Hooks fail open; scope stays prose | Workers still self-report attempts
NOTES: Read this table by row. The attempt cap went from a sentence, to statectl refusing to re-dispatch a facet the handler reported exhausted, to the coordinator reading recorded attempts before every fresh session and holding the row until the operator approves more. The tool-call budget went from prose, to a hook, to the tool hub, which can extend a session that is still producing new evidence. Scope stayed prose for all of V2. V3 is the first version that checks a destination at all, and that check is on arguments, not on the network. State writes went from one tool to one write path that a replay can verify. The bottom row is the honest one. V2's hooks fail open by design. In both V2 and V3 the worker still reports its own attempts; what changed is who reads the count and who stops the next session. Most gates are still requested on the handler's own judgment.

## 35 [screenshot] V3 · October — The console. Redacted, like a good report.
NOTES: This is an archived run, captured read-only, with identifying fields redacted. It is not a live console and not a run I am starting on stage. What matters is the relationship between what the operator sees and what was recorded. Findings, Activity and Intel are views over engagement artifacts and ledger state, not the model's latest persuasive summary of how well it thinks things went. ¶ In the live console, every action goes through a shared command registry and the server checks it, whether or not a button happens to be visible. The console matters because an operator has to see what happened and what is still owed. But a polished interface cannot repair missing evidence. It can only make the missing evidence look more expensive.

## 36 [screenshot] V3 · October — The ledger. Every event, even the embarrassing ones.
NOTES: This is the raw event view of an archived lab run. Every state change is a typed event: handler spawns and returns, target memory, notes, coverage, finding reviews, gates, scope rules, and hops, where the model binding changed mid-run. Sequence 409 is a hop: the handler was stuck, and the chain moved it to a different model with the reason recorded. Nothing on this page was written by a model summarising itself; it is what the code recorded when it happened. The hostnames and account names are redacted in the capture, not in the product.

## 37 [screenshot] V3 · October — Roles and fallback chains, as configured.
NOTES: The Settings page is harness.yaml with a form on it. Each role has a primary binding, a fallback chain, an optional stuck-escalation chain, tool-call caps and retire thresholds. The reviewer and reporter start on a non-Anthropic binding because they write about exploit chains and kept getting flagged; the planner starts on Opus because it has no tools and rarely does. Changing a chain is a form edit; the coordinator reads the new config live. The names will be different by the time you watch this, which is rather the point.

## 38 [timeline] V3 · October — The skills survived two rewrites. Unlike everything else.
LEAD: such portable. many references. wow.
STEP: V2 · August — First commit: 36 skills, 137 references.
STEP: V2 · October — Last commit: 39 skills, 204 references.
STEP: V3 · October — Migrated: all 243 files.
STEP: V3 · today — 47 skills, 240 references.
NOTES: These counts come from the git trees at the named commits, not from a README projected backwards. By the last V2 commit that is thirty-nine skills and two hundred and four references. All of those two hundred and forty-three files were carried into the first V3 commit, and two hundred and twenty-six were byte-identical. ¶ That is the clearest evidence I have that the library was a more durable asset than its orchestration. It kept changing: today there are forty-seven skills and two hundred and forty references, and only forty-three of the files V2 ended with are still byte-identical. Durable does not mean frozen, and file counts do not measure quality. The point is portability: the method survived a runtime change and kept improving.

## 39 [diagram] V3 · October — Skills load in layers. Tokenmaxxing is a skill issue.
STEP: Assignment — The planner gives one objective, a stop condition and a skill name.
STEP: Skill spine — Method and decision tree arrive in the worker's first message.
STEP: Chosen branch — The worker opens the reference for the surface it commits to.
STEP: New family — Crossing into another area loads that area's spine.
NOTES: Skills use progressive disclosure. The spine, a skill's main file, gives the method and routes to deeper references. The worker opens the branch it needs instead of loading every technique first. Take template injection: the spine says to confirm that the server evaluates the input, identify the engine, and only then read the reference for that language family. That is a decision structure, not a bag of payloads. ¶ The planner gives the assignment and names the skill; it does not paste a technique tutorial into every brief. The split appeared early: on the second day of the V2 repository, a commit stripped technique knowledge from the agent prompts because it belonged in skills. V3 kept the same separation. There is still instruction overhead, and opening a reference does not prove the model will use it well. But the knowledge has a discoverable home and a reason to enter the context.

## 40 [cards] V3 · October — A skill is mostly questions.
CARD: What would prove it? — An oracle that tells success from silence. Choose it before testing.
CARD: What is the control? — The legitimate request. Same data back means no bypass.
CARD: What happens next? — Each reference ends by naming the next branch to investigate.
NOTES: The most valuable parts of a skill are often its questions, not its commands. A silent sink is not automatically a negative result, so what oracle would make it observable? If you claim an access-control bypass, does the legitimate path return the same data to the same account? If this branch ends, what should you investigate next? The source-audit material states the negative-control question plainly: getting data is not the same as getting data this caller should not have been able to get. ¶ I want these judgments preserved across models and across rebuilds. They are also fallible documentation, and living in my repository does not make them original research: much of the corpus builds on established public methodology. The engineering asset is the curated, operational form: boundaries, controls and routing that arrive at the moment a worker makes a decision.

## 41 [meme] V3 · October — Context windows.
PANELS: Wait, it’s all a cache? | Always has been
NOTES: This sentence comes from the V2 redesign proposal: the context is a cache; the ingested state is the truth. It survived my decision not to follow that proposal in place. In V2, the same fact could live in host state, container files and return summaries, with the orchestrator transcribing between them. The proposal describes one failure: a missing state-file pointer made a handler start fresh, report a lower attempt count, have its return refused, and stay stuck as active. The state checker did its job; the protocol around it was broken. ¶ V3 records facts as typed events in the ledger and rebuilds working context from that state. Judgment, such as the hypothesis and what to try next, travels in a bounded hand-back, which is the worker's closing report to the coordinator. One caveat: the ledger is the operational authority, not an oracle of objective reality. A worker can record something false. Persistence solves continuity. Evidence and review still have to solve truthfulness.

## 42 [diagram] V3 · October — Events in. Snapshot out. Replay must agree.
STEP: Event — Typed. Workers use record_* tools; coordinator and operator use code.
STEP: Admit — Validate the requested mutation before committing it. Rejection leaves state unchanged.
STEP: Fold — Updates only the rows its kind declares. Never refuses.
STEP: Persist — Event and touched rows written in one transaction.
STEP: Verify — magi state verify: stored snapshot must equal a replay.
NOTES: The ledger is one SQLite file per engagement, and EventStore.apply is its only write path. Every event is admitted first: normalised, actor-checked so a worker cannot record an operator decision, passed through the secret gate on client and bug-bounty work, then through the kind's own rules. A refusal leaves no trace, and a batch is all or nothing. Only then does the fold run. The fold is deliberately boring: it updates the rows its kind declares and never refuses. That is ADR-0006, and the reason is time. Rules tighten, but ledgers outlive their engagements. A fold that refused would make an archived ledger fail to replay the day a rule changed. So magi state verify can always compare the stored snapshot with a fresh replay of the log. ADR-0003 applies the same discipline to prose: the coordinator's notes became typed journal events, or lines rendered from events, instead of a blob that readers searched for substrings. ¶ A rejected state mutation is not committed to the event store; errors can still appear in operational logs. Do not say a rejected request leaves no trace anywhere.

## 43 [diagram] V3 · October — Sessions die. The work stays. We’re so back.
STEP: Work one stage — Starts from an objective, a stop condition and a ledger digest.
STEP: Record facts — Facts, attempts and evidence references go in as typed events.
STEP: Hand back judgment — The worker writes its hypothesis, risks and next objective.
STEP: Retire deliberately — At the context limit the session gets one wrap-up turn, then ends.
STEP: Continue fresh — A new session rebuilds itself from the ledger.
NOTES: A handler works one stage. It resumes within that stage for a gate answer or a correction, but a new stage starts a fresh session. A session also retires on purpose when it reaches the configured context line, currently forty percent of the window unless a lower cap applies. It gets one wrap-up turn, and the next session continues from the ledger. Forty percent is a chosen operating threshold, not a universal optimum. ¶ The hand-back needs room to carry judgment: an early limit of six hundred characters was too small. The commit that resized it from recorded hand-backs reports that twenty-five of thirty screen-helper summaries and thirteen of fourteen handler summaries were refused at that limit. Limits need observations, not tidy numbers. Oversized hand-backs are refused whole, never silently cut. ¶ The V2 redesign document estimated 8–12 handler spawns per supervised target and 25–36K tokens reloaded per spawn, so 250–350K tokens per target. Those are estimates; I never measured V3 savings.

## 44 [cards] V3 · October — Modes decide which gates wait.
LEAD: Out of scope never passes.
CARD: supervised — The engagement type decides. On client work, noise, state changes and destructive steps wait.
CARD: auto — Same decisions, nobody watching. A pending gate waits, or ends the run paused.
CARD: ctf — Approves and logs other gates. Private and lab-TLD hosts join scope automatically.
NOTES: A gate is a decision the operator owns, recorded in the ledger. There are thirteen kinds, and one function decides each. Out-of-scope is denied in every mode. Budget and operator gates wait in every mode: money, attempt ceilings, tool installs and questions only a human can answer. In ctf, everything else is approved and logged, except a scope gate for a host outside private ranges and lab domains. Otherwise the engagement type decides. On client work, scope, noise, state-change, credential use, new hosts, destructive actions and checkpoints all wait. Auto makes exactly the same decisions as supervised; it just does not expect you to be watching. With --no-wait, the run ends paused at the first pending gate. A parked worker holds no process: its turn ends, and the coordinator resumes it once the gate is decided. One honest caveat: for most kinds, the handler still decides when to ask. Code owns the wait and the answer.

## 45 [statement] V3 · October — Scope is an argument check. Please stop calling it a sandbox.
LEAD: Every call gets checked for the destinations it names. The pod’s network stays open.
• It catches a model’s mistakes. An adversary walks through it.
• Encoded or computed destinations can escape the check.
• I built an egress sidecar. Then I deleted it. We don’t talk about it.
NOTES: This is the sentence I most want to keep intact when someone retells the talk. Scope enforcement here is an argument check, not network containment. The check reads command lines, the content of files a program will act on, typed terminal lines and GUI connection hosts for the destinations they name. The pod's network itself is unfiltered. ¶ V3 first built a managed pod with an egress sidecar, then removed it a week later. The decision record says why an address list is not scope: shared CDN addresses, encrypted connection metadata, HTTP/3 and a VPN inside the pod all break the mapping. A partial control could read as a guarantee it does not provide. Removing it did not make the argument check stronger; it made the claim narrower and more honest. The check helps stop a model from accidentally aiming a tool at the wrong place. Encoded payloads and destinations computed at run time can escape it. It is not a force field, and it does not stop an adversary.

## 46 [meme] V3 · October — Scope checks, four levels.
PANELS: Emulate the shell | Test against real bash and zsh | Read the pane back when unsure | Test the refusals too
NOTES: Checking shell text is a software project, not a regex and a feeling. The session-line decision record reports a comparison against real bash and zsh: two thousand nine hundred and eighty-eight key sequences, six hundred and twenty-five cases where the tracked line differed from the shell's buffer, and seven shapes that let a destination pass. That led to a deliberately small set of known keys, with a read-back of the terminal pane for anything else. Key rebinding and history expansion at Enter are still unchecked. ¶ Scope changes also pass a replay gate over archived calls and a synthetic corpus. Every refused synthetic case has an in-scope twin that must pass, because refusing everything is not success. Known residual passes are pinned too, so a change in what the checker can see is visible. None of this makes the policy a network boundary; it makes its behavior and limits less mysterious. This is galaxy brain only in the sense that every extra forehead is another failure mode I now own.

## 47 [cards] V3 · October — Roles, skills, tools. One home each. No roommates.
CARD: Role prompt — Defines the job: responsibility and the judgment expected from that role.
CARD: Skill — Holds the craft: technique and methodology, loaded when a stage needs it.
CARD: Typed tool — Defines what can run and which data shapes are valid.
NOTES: One source of tangled prompts is asking the same text to do four jobs. In V3 the coordinator, which is code, owns protocol: allocation, lifecycle and stopping. A role prompt defines responsibility and the judgment expected from that role. Skills hold the craft. Tools define which capabilities exist and what data they accept. The planner makes the split clearest: it is the judgment half of a coordinator whose other half is code, it returns structured answers, and it has no tools. ¶ A handler can act, but only through its role's tool surface. A reviewer gets a different assignment and different tools. Nor is it a reason to create a separate agent for every vulnerability class. The same handler can change technique by loading another skill, without becoming a new employee on a very strange org chart.

## 48 [code] V3 · October — Capabilities are declared. In writing.
NOTES: These are selected declarations from the actual registry. Recording a finding and giving a verdict are separate capabilities, and the reporter writes deliverables through its own tool. Workers originally had one generic emit tool that accepted a free-form event object. A model often learned a field's shape by being refused, one wasted call at a time. Typed record tools replaced it, with schemas generated from the event models. Keeping both paths was rejected because it would have preserved the weaker route. ¶ There is a limitation in this excerpt: the reviewer has exec. It has no write tool, but a shell command can write, so read-only behavior inside the pod is a prompt rule, not a filesystem sandbox. A narrower declaration is useful. I will not call it stronger isolation than it is.

## 49 [diagram] V3 · October — One exec call, frisked before it runs.
LEAD: A refusal comes back as text: REFUSED: and the reason.
STEP: Count — The hub charges the session's tool-call budget before the tool runs.
STEP: Check scope — Each destination in the line: excluded, untraced, in scope or unknown.
STEP: Apply policy — Unknown host: refuse, open a gate, allow or add, per engagement policy.
STEP: Run in the pod — docker exec in the pod. Past 45 seconds it becomes a job.
STEP: Parse and record — At job end, known output formats become observation events in the ledger.
NOTES: Follow one exec call. The worker's pi session calls the tool over MCP, and the hub charges it to the session's budget before the body runs. The command line is parsed by one shell lexer and every destination is decided in order: loopback passes, an exclusion is refused, a host variable with no traceable origin is refused, an in-scope name passes. Anything else goes to the unknown-host policy: refuse; open a scope gate and refuse until the operator decides; allow; or, in ctf, add private and lab-TLD hosts. A line that contacts a destination also takes a token from the engagement's rate limit. A destination that is only mentioned, say in a grep, gets a note instead of a refusal. Then the hub runs it in the pod. After forty-five seconds a foreground command becomes a job. The model sees a clipped result; raw output stays in the pod. Since the thirtieth of October, recognised formats such as nmap XML or NetExec's databases become observation events when the job ends.

## 50 [diagram] V3 · October — Confidence is free. Proof costs a pointer.
STEP: Handler — Records a draft, an evidence pointer and a claim.
STEP: Proof check — Code checks that the cited marker exists at that pointer.
STEP: Reviewer — Challenges the evidence, the meaning and reproducibility.
STEP: Promotion — Code copies accepted artifacts to the engagement directory.
STEP: Deliverable review — Traces claims, reconciles counts, marks unfinished work UNREVIEWED.
NOTES: A handler records a finding with its draft, its evidence and, optionally, a proof pointer. The harness checks whether the cited marker occurs in indexed command output or an evidence file. On client and bug-bounty profiles, the default proof floor refuses a high or critical finding unless its proof is checked. That check is deliberately modest: it proves the line exists at the pointer, and a command could print its own marker. The reviewer still has to judge whether the claim holds. By default a reviewer comes from a different model family than the author, though both share the skills. ¶ Code promotes accepted material. The reporter then writes the deliverable set, which gets its own review for causal claims, counts and consistency. A partial review is not conclusive: every assigned document needs a verdict. If the process cannot conclude, the artifact is marked UNREVIEWED instead of being accepted by exhaustion of patience. ¶ Close-out follows the same shape: owed reviews settle, one reporter session writes analysis and the type’s documents, another model family reviews each one, only documents sent back are rewritten, and code promotes the files. A document without a conclusive review gets an UNREVIEWED DRAFT banner.

## 51 [cards] V3 · October — Know which model actually picked up.
LEAD: A binding: one model on one runner, with its billing and limits.
CARD: Pick by role — Judgment, bulk work, vision and formatting do not need the same model.
CARD: Record what happened — Log the served model, the failure cause and each fallback hop.
CARD: Label the accounting — Subscription usage gets a list-price estimate. Say so on the report.
NOTES: V2 pinned Claude models by role. A model-agnostic provider tier existed in the target architecture, not in the running system. V3 makes bindings explicit: a name connects a runner, a model, a thinking level, a family, billing and limits. Roles then pick a primary binding and a fallback chain. That freedom was a motivation for rebuilding, but freedom without visibility is just a larger configuration file. ¶ I want to know what actually served each turn, why work moved and what the cost figure means. A subscription binding's list-price-equivalent cost is useful for comparison, but it is not an invoice, so it must be labelled. The particular models will change, so please do not treat today's chain as a buying guide. What matters is that the choice is inspectable and replaceable, and that it fits the engagement's data policy: a configured provider does not authorise sending a client's material to it. ¶ Why several providers at all: cost and limits, cheap curiosity once pi replaced three runner integrations with one, and independent review from a different model family. Provider diversity against refusals was the side effect, not the goal.

## 52 [code] V3 · October — Switching models: one line. Choosing one: one week.
NOTES: This is a real role configuration excerpt. The planner's chain gained another fallback in a one-line commit on 29 October. The handler has a different primary, a fallback list, a stuck-escalation list and a tool-call budget. The scout has a smaller allowance. Consolidating the runners into pi cut the number of client and session implementations while keeping provider choice in the harness. It also added explicit dependencies. ¶ The decision record admits that Anthropic subscription access depends on an authentication extension and may stop working if the provider enforces its documented restrictions; no API-key fallback is configured for it. That belongs in the operational story. Before relying on a binding, a conformance check tests its real behavior: instructions, tool isolation and image delivery where needed. A configuration that parses is not necessarily a working model.

## 53 [diagram] V3 · October — Name the failure. Then handle it.
STEP: Observe the turn — Record how it ended, its usage and the model that answered.
STEP: Classify the cause — Refusal, empty turn, rate limit, billing or infrastructure.
STEP: Apply the matching policy — Stop, cool down, resume or start a fresh session.
STEP: Record the move — Log one fallback hop with its cause and provenance.
NOTES: One useful discovery was that the agent CLI could silently retry a refused turn on a hardcoded fallback and persistently swap the session model. The coordinator had selected one model and received a normal-looking completed turn from another. That is a provenance failure before it is a performance question. V3 disabled that behavior and recorded the served model. ¶ The broader lesson is classification. Rate limits, billing failures, refusals, empty turns and unavailable infrastructure need different responses. A busy binding is waited for, not automatically replaced. A provider rate limit cools every binding of that provider. An infrastructure failure is not charged to the target's attempts. Every move along the configured chain is recorded rather than hidden. This is not a lesson in rewording requests until a provider agrees. Prohibited work is not rerouted. A worker reports a blocked class; the harness applies a bounded policy and shows the outcome to the operator. The useful asset is explicit failure handling, not model-shopping.

## 54 [code] V3 · October — A refusal is now a type. Growth.
LEAD: It skips the whole model family. An empty turn only skips the binding.
NOTES: V3 classifies the ending before deciding what moves. This is the actual ChainWalk branch: a refusal marks the binding's configured model family as refused; an empty turn avoids that binding. The family-skip behavior landed with 9612df6, and ee9e754 consolidated role walks into one implementation. This is configured policy, not the worker improvising a list of models until somebody agrees. The stopped session is retired, recorded tool work can survive, and exhausting the applicable chain reaches an operator decision rather than an infinite retry. Family is also not provider: a provider can serve multiple families, while billing or capacity failure cools provider access separately. The next worker receives recorded tool calls, not the previous refusal's wording. I am describing this harness's behavior, not claiming its family grouping reveals the providers' internal safety implementation. ¶ Provenance also mattered: 9612df6 detected served-model mismatches; e014d82 disabled the old Claude CLI’s silent fallback. That is historical adapter behavior, before the pi cutover.

## 55 [code] V3 · October — The reviewer comes from another family. Dinners are tense.
LEAD: An adversarial refuter is still on the roadmap.
NOTES: Adversary review here means the reviewer comes from a different model family than the author. The goal is mainly catching false positives; changing the provider logo is secondary. The exclusion is a real coordinator setting, implemented for drafts and deliverables in 8134141 and restored explicitly in harness.yaml by a449b94. With no eligible family, that implementation leaves review owed behind an operator gate instead of pretending independence happened. The excerpt shows actual role-chain lines plus the exclusion setting, selected from separate locations in the October thirtieth config. opus is Anthropic, gpt-sol OpenAI, glm Z.ai served by Mistral, and mistral-large the Mistral family. Different family does not guarantee different reasoning or a correct verdict. Also, the adversarial refuter before the reviewer is only on the roadmap. That extra stage is not built; do not give my diagram credit for a teammate who does not exist. ¶ Selected configuration lines; trailing comments omitted for projection. Model names and chains are a dated snapshot, not a recommendation.

## 56 [code] V3 · October — Approved. Still flagged. Excellent paperwork.
NOTES: The first quotation is the exact visible refusal received during preparation of this talk on October thirtieth. I am not assigning a particular tool call or target as its trigger. It says the account is in the Cyber Verification Program and still has requests flagged at that access level. That is stronger provenance than inventing a representative error message. The second quotation is the opening of an actual OpenAI errorMessage retained in an assistant transcript. Its full text continues with Advanced Account Security and compatible hardware-key requirements, and says other safeguards still apply. These are observations of my account and runs, not model rankings. August's acceptance commit and today's message are different evidence; I am not projecting this wording backward into August. Approved, configured, available and actually served remain different facts. The paperwork state machine has excellent job security. ¶ Anonymised lookup: transcripts/assistant-16b0aa5b-bf50-45a4-a0b2-a1dcca2a911d.jsonl:6, message.errorMessage, 2026-10-30T01:52:30.802Z; target-bearing directory omitted.

## 57 [meme] V3 · October — Refusals today: mid.
PANELS: such refusal | many fallback | four models | still finished | wow
NOTES: Where it stands now. On 30 October I watched a lab run change model four times because of refusals and fallback, and the run still finished, because every hop was classified and written to the ledger with who actually answered. Refusals are still annoying. They are no longer a mystery. Classify the ending, keep the state outside the session, record the served model, and bound how far routing may walk. That is the whole policy.

## 58 [timeline] V3 · October — Some of the best commits deleted things. Cleansing.
STEP: 8 October — Removed the old session-broker workarounds.
STEP: 11 October — Replaced three agent CLIs with one runner, pi.
STEP: 12 October — Replaced a generic emit tool with typed record tools.
STEP: 14 October — Removed the egress sidecar, which promised more than it enforced.
STEP: 15 October — Replaced the prose note blob with journal events.
NOTES: Building helped me understand what could be removed. The old session broker addressed a real limitation in V2's execution transport. Once V3 had native persistent sessions, the workaround did not need to remain as a permanent monument. Three separate agent CLIs were reduced to one because each brought its own images, auth checks, tool shapes and update recipes. Generic event emission became typed tools. The egress sidecar went away when I could no longer defend the guarantee people might infer from it. A prose note blob stopped serving as an informal event bus. ¶ These are not all improvements of the same kind, and deletion alone is not evidence of correctness. They are decisions that became clearer by building and observing the system. The decision records preserve the rejected options and the consequences. The most valuable output of a rewrite may be a better explanation of why a component should not exist.

## 59 [cards] V3 · October — Unfinished? Say so. Loudly.
CARD: Do the boring part in code — Code copies reviewed files directly and turns long commands into jobs.
CARD: Partial means partial — Every assigned document needs a verdict. Otherwise it is marked UNREVIEWED.
CARD: Refuse, don't truncate — Oversized hand-backs are rejected with a length error, never silently cut.
NOTES: The mechanism changes are deliberately boring. V2 told the orchestrator to cat a reviewed container file and Write it on the host, which put a model in the copying path. V3's promotion code reads the file and writes it directly. That removes model retyping; I am not claiming it proves arbitrary-size transfer integrity. A long-running foreground command now becomes a job past a soft limit, instead of holding the request open indefinitely. ¶ Reviews require a verdict on every assigned document, and an unfinished review cannot become implicit acceptance. Oversized hand-backs are refused whole, with an error that says how much to cut. None of this requires asking the model to be more careful in bold capitals. There are still prompt-only rules and known gaps. The improvement is making those distinctions visible, so a pleasant-looking artifact is less likely to be mistaken for a completed obligation.

## 60 [diagram] V3 · October — A debrief that changes nothing is a diary.
STEP: Run — Keep evidence, transcripts and operator interventions.
STEP: Debrief — Ask what failed in the pipeline as well as on the target.
STEP: Triage — Mark each lesson done in code, prose-only or open.
STEP: Change the right layer — Change code, a tool contract, a skill or the operating practice.
STEP: Keep the regression — Add a test or replay case so the failure cannot quietly return.
NOTES: A useful debrief asks how the pipeline behaved, not only what vulnerabilities it found. Where did the operator intervene? What was repeated? What evidence was missing? What remained on the target? V2 kept a backlog distilled from debriefs with three honest categories: done, meaning an implemented mechanism; prose-only, meaning guidance that still relied on compliance; and open. In the last V2 commit it has sixteen done rows, three prose-only and two open. That taxonomy is more useful than calling every prompt edit a fixed bug. ¶ V3's ledger-derived debrief includes coverage verdicts, budget pressure, dead ends, open gates, reviews and cleanup, and archived calls feed scope regression replay. A debrief is not independent verification of everything it says. It is a structured place to find failures worth investigating, then move the fix into the lowest layer that can own it. Otherwise a debrief is a very articulate souvenir.

## 61 [numbered] In hindsight — Seven lessons.
ITEM: The skills are the asset. The rest is plumbing.
ITEM: The ledger holds the truth. Context only caches it.
ITEM: A limit nobody reads is a wish.
ITEM: Roles, skills and tools live in separate homes.
ITEM: Know which model actually picked up.
ITEM: Build it to understand it. Then rebuild it, apparently.
ITEM: A debrief that changes nothing is a diary.
NOTES: Looking back over the three versions, seven things held up. One to three: keep skills portable across runtimes, keep the truth outside the context window, and put limits in code that something actually reads. Four and five: give roles, skills and tools separate homes, and own the model choice, including what happens when a model refuses. Six and seven: build enough of the system to understand it, then make every debrief change something. The versions are the evidence; none of them is a benchmark.

## 62 [cards] Takeaways — Before you add another agent (please don’t).
CARD: Extract skills, persist state — Move technique out of role prompts. Persist facts, attempts, dead ends and obligations.
CARD: Make one limit real — Move a limit the model merely obeys into code. Test that the code reads it.
CARD: Keep one embarrassing failure as a test — Keep one debrief failure as a test that fails if the failure returns.
NOTES: If you already have a harness, here are three changes you can make without a rewrite. First, extract reusable technique from your role prompts into skills, and pick one durable home for facts, attempts, dead ends and obligations. Be explicit about what still lives elsewhere. Second, take one limit that you currently trust the model to obey, move it into code, and test that the code actually reads it. While you are there, make model identity, failure cause and evidence traceable, including the case where a review does not finish. ¶ Third, take one real failure from a debrief and keep it as a regression test. If you do not have a harness, build a loop small enough that you can explain every transition before adding more roles. The seven lessons reduce to an old engineering idea: make the important state and boundaries explicit. The new part is how confidently an AI system can narrate around the places where you forgot to.

## 63 [closing] calimsec — Questions? Please do not ask the clanker.
LEAD: such questions. no clanker. wow.
• calimsec.com
• calimsha on Discord · Twitter · GitHub
NOTES: Thank you. The point of the talk was not a repository name. It was knowing what I am willing to trust: skills stay portable, the truth lives outside the context window, real limits live in code, and a debrief that changes nothing is a souvenir. I am happy to argue about where I drew the boundaries wrong. I will not discuss exam content, private targets or unpublished numbers. Find me as calimsha on Discord, Twitter and GitHub, or at calimsec.com. The closing joke: the model is parked at a gate, so the questions go to the human.
