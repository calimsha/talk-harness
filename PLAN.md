# Run of show — *So Long, and Thanks for All the Refusals*

45 minutes: 41 of talk, 4 of questions. 64 slides, 13 of them memes. Times are the per-slide budget in the speaker notes; the cumulative column is where you should be when you *leave* the act.

## Before you start

- `cd /mnt/labs/talk-harness && python3 -m http.server 8765 --bind 127.0.0.1`, open <http://127.0.0.1:8765>, press **S** for the speaker view (notes + timer), **F** for fullscreen on the projector window.
- Everything is local: fonts, images, reveal.js. No Wi-Fi needed.
- Keys: → / space next, ← back, **O** overview, **.** blanks the screen, **?** help.
- Not on any slide, not to be said: target names, client or program names, exam content, XBOW numbers, run costs other than the one on slide 28, your real name.
- Words: *orchestrator* is V2's model, *coordinator* is V3's code. Slide 11 says so; keep it straight afterwards.
- `talk.pptx` is the editable copy (native text; install Geist for the exact look, otherwise PowerPoint substitutes). `talk.pdf` is pixel-exact.

## Acts

### Open — slides 1–5 · 3 min · leave at 3 min

| # | Slide | Beat |
|---|---|---|
| 1 | So Long, and Thanks for All the Refusals | In mid-to-late July 2026 I looked at the OSAI exam reports, saw that everyone seemed to have a harness, and panicked. |
| 2 | Why I’m qualified to be wrong about this | Pentester first, ML second. |
| 3 | Everyone had a harness. Peak FOMO. (meme) | I started building in mid-to-late July 2026. |
| 4 | The competition, as described by the competition. | Before building anything I looked at what existed. |
| 5 | Three versions, July to October. Very normal. | The map for the next forty minutes: four months, three versions. |

### V1 · July — slides 6–10 · 3 min · leave at 6 min

| # | Slide | Beat |
|---|---|---|
| 6 | V1: a harness made of Markdown and optimism. | V1 was Markdown skills and agents inside Claude Code, with commands reaching Exegol through exegol-mcp. |
| 7 | The V1 enforcement model. No cap. (meme) | In V1 a limit was a sentence in a prompt, and the model it was meant to stop was also the only thing counting. |
| 8 | The library, V1 edition. | The skills grew with the work. |
| 9 | V1, week one. (meme) | The first refusal arrived in week one of V1, well before the harness did anything useful. |
| 10 | Why V1 died. | V1 did not fail on one bad day; it ran out of ways to improve. |

### V2 · August: the shape and the controls — slides 11–14 · 3 min · leave at 9 min

| # | Slide | Beat |
|---|---|---|
| 11 | V2: the same agents, now with adult supervision. | V2 is V1's pipeline with controls added as code. |
| 12 | Skill issue? No, prompt issue. | Three failures from V2's first two weeks, while its rules were still prose. |
| 13 | Ten days of bolting controls onto prompts. | These dates come straight from V2's commit history. |
| 14 | Enforcing a cap: a choice. (meme) | Two ways to enforce a cap, and V2 tried both in order. |

### V2 · Refusals — slides 15–17 · 2 min · leave at 10 min

| # | Slide | Beat |
|---|---|---|
| 15 | I tried several things. None was magic. | First, I made authorization and context explicit; the dedicated preamble commit is August twenty-third. |
| 16 | The receipt said Sonnet 5. | Two fragments from the August lab ledger: the error text recorded by one guardrail entry, and the task description of another. |
| 17 | So I built a refusal logger. (meme) | The August lab debrief reports nineteen recorded guardrail events and at least one more that could not be recorded after four attempts. |

### V2 · Field runs, in date order — slides 18–27 · 6 min · leave at 17 min

| # | Slide | Beat |
|---|---|---|
| 18 | The lie got promoted to the report. | Lab C, August. |
| 19 | After compaction, the orchestrator went delulu. (meme) | After a context compaction the orchestrator rebuilt the story from pre-compaction framing instead of the ledger. |
| 20 | Three handlers died. The queue followed. It’s so over. | On August twenty-second, the incident commit reports three handlers dying at the same step on what its post-mortem calls a false-positive cyber classifier. |
| 21 | The call came from inside statectl. | This is the removed return statement, verbatim from the parent of commit 5d43e33. |
| 22 | The 4.6 pin, lowkey carrying. (meme) | One returned shell output was enough to trip a conversation-level classifier on the next spawn. |
| 23 | One handler per conversation, by order of the classifier. | Lab D, August. |
| 24 | Two reviews later. Cooked. (meme) | This comes from an anonymised debrief of a source-audit engagement with a live instance. |
| 25 | Attempt cap: 24. Ratio: 59. | These figures come from anonymised V2 debriefs. |
| 26 | Two orchestrators. Zero mutex. Sus. (meme) | An agent listing reported the owning orchestrator as completed, and a successor was spawned onto the same engagement. |
| 27 | Five severities, gently talked down. | Audit F, September, a white-box audit of an open-source collaboration platform against a local instance. |

### The bill, the post-mortem and the rewrite · October — slides 28–32 · 3 min · leave at 20 min

| # | Slide | Beat |
|---|---|---|
| 28 | One session. $679. Mostly the 4.6 pin. | This is the cost screen of one V2 session on Claude Code: a day of wall time, about six hundred and eighty dollars of usage at list price, and about four fifths of it on the Opus 4.6 pin that the classifier had pushed every offensive spawn onto. |
| 29 | Why V2 died. | V2 worked, which is the dangerous kind of failure. |
| 30 | So I rewrote it. On purpose. Main character energy. | There were five motivations, and none was a benchmark result. |
| 31 | The logs kept the receipts. | Two of my own messages from the sessions where V3 was built. |
| 32 | How I actually understood V2. Lowkey painful. (meme) | These repositories were built with coding-agent assistance, and the early commit trailers say so. |

### V3 · October: MAGI — slides 33–61 · 20 min · leave at 40 min

| # | Slide | Beat |
|---|---|---|
| 33 | V3: MAGI. The code is in charge now. Based. | The big change is not the interface; it is who owns the loop. |
| 34 | Who owns what, in each version. | The V1 column is from memory; V2 and V3 come from the repositories. |
| 35 | The console. Redacted, like a good report. | An archived run, captured read-only, with identifying fields redacted. |
| 36 | The ledger. Every event, even the embarrassing ones. | This is the raw event view of an archived lab run. |
| 37 | Roles and fallback chains, as configured. | The Settings page is harness.yaml with a form on it. |
| 38 | The skills survived two rewrites. Unlike everything else. | These counts come from the git trees at the named commits. |
| 39 | Skills load in layers. Tokenmaxxing is a skill issue. | Skills use progressive disclosure. |
| 40 | A skill is mostly questions. | The most valuable parts of a skill are often its questions, not its commands. |
| 41 | Context windows. (meme) | This sentence comes from the V2 redesign proposal: the context is a cache; the ingested state is the truth. |
| 42 | Events in. Snapshot out. Replay must agree. | The ledger is one SQLite file per engagement, and EventStore.apply is its only write path. |
| 43 | Sessions die. The work stays. We’re so back. | A handler works one stage. |
| 44 | Modes decide which gates wait. | A gate is a decision the operator owns, recorded in the ledger. |
| 45 | Scope is an argument check. Please stop calling it a sandbox. | This is the sentence I most want to keep intact when someone retells the talk. |
| 46 | Scope checks, four levels. (meme) | Checking shell text is a software project, not a regex and a feeling. |
| 47 | Roles, skills, tools. One home each. No roommates. | One source of tangled prompts is asking the same text to do four jobs. |
| 48 | One exec call, frisked before it runs. | Follow one exec call. |
| 49 | Confidence is free. Proof costs a pointer. | A handler records a finding with its draft, its evidence and, optionally, a proof pointer. |
| 50 | Know which model actually picked up. | V2 pinned Claude models by role. |
| 51 | Switching models: one line. Choosing one: one week. | This is a real role configuration excerpt. |
| 52 | Name the failure. Then handle it. | One useful discovery was that the agent CLI could silently retry a refused turn on a hardcoded fallback and persistently swap the session model. |
| 53 | A refusal is now a type. Growth. | V3 classifies the ending before deciding what moves. |
| 54 | The reviewer comes from another family. Dinners are tense. | Adversary review here means the reviewer comes from a different model family than the author. |
| 55 | Approved. Still flagged. Excellent paperwork. | The first quotation is the exact visible refusal received during preparation of this talk on October thirtieth. |
| 56 | Refusals today: mid. (meme) | Where it stands now. |
| 57 | Some of the best commits deleted things. Cleansing. | Building helped me understand what could be removed. |
| 58 | Unfinished? Say so. Loudly. | The mechanism changes are deliberately boring. |
| 59 | A debrief that changes nothing is a diary. | A useful debrief asks how the pipeline behaved, not only what vulnerabilities it found. |
| 60 | What V3 still gets wrong. | Three honest limits, straight from the decision records and the security notes. |
| 61 | What I would build next. | From the roadmap, in the order I would do them. |

### Closure — slides 62–64 · 5 min · leave at 45 min

| # | Slide | Beat |
|---|---|---|
| 62 | Seven lessons. | Looking back over the three versions, seven things held up. |
| 63 | Before you add another agent (please don’t). | If you already have a harness, here are three changes you can make without a rewrite. |
| 64 | Questions? Please do not ask the clanker. | Thank you. |

## Pace

- You talk fast: the budget is ~40 s per content slide and ~25 s per meme. The speaker view shows the cumulative target under each note.
- If you are 3+ minutes behind at the end of V2 (slide 27), skip slides 34 (who owns what), 42 (ledger) and 48 (one exec call); the V3 act still closes.
- If you are ahead, the V2 field runs (18–27) take extra detail well; the notes have more than the slides.

## The three stories you must land

1. **After compaction, the orchestrator went delulu** (18–19): it rebuilt the story from memory, declared a cleared blocker unrecovered, and wrote 583 lines around it. Caught by accident.
2. **The 4.6 pin, lowkey carrying** (22–23): one returned shell tripped a conversation-level classifier on the next spawn; a three-batch job became seven; the engagement finished only on the twins. Slide 28 is what that cost.
3. **Two orchestrators** (26–27): a successor spawned onto a running engagement; both wrote the ledger for an hour; five severities reconciled down.

## The three transitions

- **Why V1 died** (10): requests instead of rules, a growing .md for state, nothing in git. Leads into V2 with "the first thing I did with version control was move rules into code".
- **Why V2 died** (29): slow, drifting, brittle, in your own 6 October words. Leads into "So I rewrote it" (30).
- **What V3 still gets wrong / what I would build next** (60–61): say the limits before the audience finds them.

## Closing line

Seven lessons (62), three changes before adding another agent (63), then **Questions? Please do not ask the clanker.** Leave 64 up; the clanker is not taking questions, you are.
