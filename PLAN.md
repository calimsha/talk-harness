# Run of show — *So Long, and Thanks for All the Refusals*

45 minutes: 41 of talk, 4 of questions. 63 slides, 15 of them memes. Times are the per-slide budget in the speaker notes; the cumulative column is where you should be when you *leave* the act.

## Before you start

- `cd /mnt/labs/talk-harness && python3 -m http.server 8765 --bind 127.0.0.1`, open <http://127.0.0.1:8765>, press **S** for the speaker view (notes + timer), **F** for fullscreen on the projector window.
- Everything is local: fonts, images, reveal.js. No Wi-Fi needed.
- Keys: → / space next, ← back, **O** overview, **.** blanks the screen, **?** help.
- Not on any slide, not to be said: target names, client or program names, exam content, XBOW numbers, run costs, your real name.

## Acts

### Open — slides 1–5 · 3 min · leave at 3 min

| # | Slide | Beat |
|---|---|---|
| 1 | So Long, and Thanks for All the Refusals | In mid-to-late July 2026 I looked at the OSAI exam reports, saw that everyone seemed to have a harness, and panicked. |
| 2 | Why I’m qualified to be wrong about this | Pentester first, ML second. |
| 3 | Everyone had a harness. Peak FOMO. (meme) | I started building in mid-to-late July 2026. |
| 4 | The competition, as described by the competition. | Before building anything I looked at what existed. |
| 5 | Three versions in three months. Very normal. | The map for the next forty minutes. |

### V1 · July — slides 6–8 · 2 min · leave at 5 min

| # | Slide | Beat |
|---|---|---|
| 6 | V1: a harness made of Markdown and optimism. | V1 was Markdown skills and agents inside Claude Code, with commands reaching Exegol through exegol-mcp. |
| 7 | The V1 enforcement model. No cap. (meme) | The lost V1 is not evidence of a specific cap or failure count. |
| 8 | V1, week one. (meme) | The first version was markdown skills and agents inside Claude Code, started in mid-to-late July. |

### V2 · August: the shape and the controls — slides 9–14 · 4 min · leave at 9 min

| # | Slide | Beat |
|---|---|---|
| 9 | V2: the same agents, now with adult supervision. | V2 is V1's pipeline with controls added as code. |
| 10 | Markdown acquired a Python chaperone. | The point is the seam: the Markdown agents still run inside Claude Code, but some promises now have Python behind them. |
| 11 | Skill issue? No, prompt issue. | Three failures from V2's first two weeks, while its rules were still prose. |
| 12 | Ten days of bolting controls onto prompts. | These dates and hashes come straight from V2's history. |
| 13 | Enforcing a cap: a choice. (meme) | One early run spent about thirty calls on one unmet authentication objective, reframing each variation as a new technique. |
| 14 | A hook that actually counts. | This is the actual V2 cap configuration, not pseudocode for an API I wish existed. |

### V2 · Refusals — slides 15–19 · 3 min · leave at 12 min

| # | Slide | Beat |
|---|---|---|
| 15 | I tried several things. None was magic. | First, I made authorization and context explicit; the dedicated preamble commit is August twenty-third. |
| 16 | The receipt said Sonnet 5. | Here is an actual error fragment preserved inside the August lab ledger, followed by an actual task-class description from the same ledger. |
| 17 | Blocked: reading a file. Also blocked: cleaning up. | These are exact excerpts of recorded task-class descriptions, not newly constructed requests. |
| 18 | So I built a refusal logger. (meme) | The August lab debrief reports nineteen recorded guardrail events and at least one more that could not be recorded after four attempts. |
| 19 | Naming things, part 1. (meme) | The August twenty-second commit introduced handler-46 and generator-46: small stubs reading the base role, rather than duplicated agent bodies. |

### V2 · Field runs, in date order — slides 20–29 · 6 min · leave at 18 min

| # | Slide | Beat |
|---|---|---|
| 20 | After compaction, the coordinator went delulu. (meme) | After a context compaction the coordinator rebuilt the story from pre-compaction framing instead of the ledger. |
| 21 | The lie got promoted to the report. | Lab C, August. |
| 22 | Three handlers died. The queue followed. It’s so over. | On August twenty-second, the incident commit reports three handlers dying at the same step on what its post-mortem calls a false-positive cyber classifier. |
| 23 | The call came from inside statectl. | This is the removed return statement, verbatim from the parent of commit 5d43e33. |
| 24 | The 4.6 pin, lowkey carrying. (meme) | One returned shell output was enough to trip a conversation-level classifier on the next spawn. |
| 25 | One handler per conversation, by order of the classifier. | Lab D, August. |
| 26 | Two reviews later. Cooked. (meme) | This comes from an anonymised debrief of a source-audit engagement with a live instance. |
| 27 | Attempt cap: 24. Ratio: 59. (meme) | These figures come from anonymised V2 debriefs. |
| 28 | Two orchestrators. Zero mutex. Sus. (meme) | An agent listing reported the owning coordinator as completed, and a successor was spawned onto the same engagement. |
| 29 | Five severities, gently talked down. | Audit F, September, a white-box audit of an open-source collaboration platform against a local instance. |

### The rewrite · 7 October — slides 30–32 · 2 min · leave at 20 min

| # | Slide | Beat |
|---|---|---|
| 30 | So I rewrote it. On purpose. Main character energy. | There were five motivations, and none was a benchmark result. |
| 31 | The logs kept the receipts. | These are short excerpts of my own messages, not retrospective slogans invented for the deck. |
| 32 | How I actually understood V2. Lowkey painful. (meme) | These repositories were built with coding-agent assistance, and the early commit trailers say so. |

### V3 · October: MAGI — slides 33–60 · 20 min · leave at 40 min

| # | Slide | Beat |
|---|---|---|
| 33 | V3: MAGI. The code is in charge now. Based. | The big change is not the interface; it is who owns the loop. |
| 34 | The loop is a package now. | This is the concrete architectural difference in V3. |
| 35 | Who owns what, in each version. | This table separates what I remember from what the repositories preserve. |
| 36 | Who actually reads each rule? | Read this table by row. |
| 37 | The console. Redacted, like a good report. | This is an archived run, captured read-only, with identifying fields redacted. |
| 38 | The skills survived two rewrites. Unlike everything else. | These counts come from the git trees at the named commits, not from a README projected backwards. |
| 39 | Skills load in layers. Tokenmaxxing is a skill issue. | Skills use progressive disclosure. |
| 40 | A skill is mostly questions. | The most valuable parts of a skill are often its questions, not its commands. |
| 41 | Context windows. (meme) | This sentence comes from the V2 redesign proposal: the context is a cache; the ingested state is the truth. |
| 42 | Events in. Snapshot out. Replay must agree. | The ledger is one SQLite file per engagement, and EventStore.apply is its only write path. |
| 43 | Sessions die. The work stays. We’re so back. | A handler works one stage. |
| 44 | Modes decide which gates wait. | A gate is a decision the operator owns, recorded in the ledger. |
| 45 | Scope is an argument check. Please stop calling it a sandbox. | This is the sentence I most want to keep intact when someone retells the talk. |
| 46 | Scope checks, four levels. (meme) | Checking shell text is a software project, not a regex and a feeling. |
| 47 | Roles, skills, tools. One home each. No roommates. | One source of tangled prompts is asking the same text to do four jobs. |
| 48 | Capabilities are declared. In writing. | These are selected declarations from the actual registry. |
| 49 | One exec call, frisked before it runs. | Follow one exec call. |
| 50 | Confidence is free. Proof costs a pointer. | A handler records a finding with its draft, its evidence and, optionally, a proof pointer. |
| 51 | Know which model actually picked up. | V2 pinned Claude models by role. |
| 52 | Switching models: one line. Choosing one: one week. | This is a real role configuration excerpt. |
| 53 | Name the failure. Then handle it. | One useful discovery was that the agent CLI could silently retry a refused turn on a hardcoded fallback and persistently swap the session model. |
| 54 | A refusal is now a type. Growth. | V3 classifies the ending before deciding what moves. |
| 55 | The reviewer comes from another family. Dinners are tense. | Adversary review here means the reviewer comes from a different model family than the author. |
| 56 | Approved. Still flagged. Excellent paperwork. | The first quotation is the exact visible refusal received during preparation of this talk on October thirtieth. |
| 57 | Refusals today: mid. (meme) | Where it stands now. |
| 58 | Some of the best commits deleted things. Cleansing. | Building helped me understand what could be removed. |
| 59 | Unfinished? Say so. Loudly. | The mechanism changes are deliberately boring. |
| 60 | A debrief that changes nothing is a diary. | A useful debrief asks how the pipeline behaved, not only what vulnerabilities it found. |

### Closure — slides 61–63 · 5 min · leave at 45 min

| # | Slide | Beat |
|---|---|---|
| 61 | Seven lessons. | Looking back over the three versions, seven things held up. |
| 62 | Before you add another agent (please don’t). | If you already have a harness, here are three changes you can make without a rewrite. |
| 63 | Questions? Please do not ask the clanker. | Thank you. |

## Pace

- You talk fast: the budget is ~40 s per content slide and ~25 s per meme. The speaker view shows the cumulative target under each note.
- If you are 3+ minutes behind at the end of V2 (slide 29), skip slides 36 (who reads each rule), 42 (ledger) and 49 (one exec call); the V3 act still closes.
- If you are ahead, the V2 field runs (20–29) take extra detail well; the notes have more than the slides.

## The three stories you must land

1. **After compaction, the coordinator went delulu** (20–21): it rebuilt the story from memory, declared a cleared blocker unrecovered, and wrote 583 lines around it. Caught by accident.
2. **The 4.6 pin, lowkey carrying** (24–25): one returned shell tripped a conversation-level classifier on the next spawn; a three-batch job became seven; the engagement finished only on the twins.
3. **Two orchestrators** (28–29): a successor spawned onto a running engagement; both wrote the ledger for an hour; five severities reconciled down.

## Closing line

Seven lessons (61), three changes before adding another agent (62), then **Questions? Please do not ask the clanker.** Leave 63 up. If nobody asks anything, that is a parked gate, not approval.
