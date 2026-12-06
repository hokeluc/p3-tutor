# Plan: Lesson on O3, context and memory in an agent (30 minutes)

## REVISIONS after focus review (these override the sections below)
- Budgets: opening+warm-up 170, A 330, B 520 (add cost: request cost is roughly the sum of window sizes over the calls; a tool result of size T loaded at call k is paid again at every later call), C 220, D 300, E 380, F 480, G+open question 550, summary 130. Total about 3,080.
- Definitions first, then figure, then the makerspace example. Drop the pile, meeting analogies (one line at most). Drop the training-data contrast, caching, sub-agents, and chunking/embeddings details (one sentence for next step).
- Say "the model remembers nothing between calls" once (B). Not in E or the misconception list.
- E: one check only (multiple choice); add notes cost and risk: notes are re-read into the window each session so keep them small; they can go stale (an expired training status).
- F: walk the lens question just in time: model sees a list of manual/section titles, picks one, a tool loads it; failure mode is picking the wrong page; manuals need titled sections; rule: just in time for the makerspace unless a query is ambiguous.
- D: keep/drop rule: keep requested day, booking made, open issues; drop raw chapter text and old calendar dumps.
- G: give worked example a cost line per step; keep faded task and the single open question. Drop the summary "explain" prompt in favour of the open question? Keep a one-line explain prompt only.

Sources the writer may cite (open each URL before linking; use them exactly as written here):
- A = Anthropic Engineering, "Effective context engineering for AI agents": https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary source; put it first in "Go further")
- B = Claude Platform Docs, "Context windows": https://platform.claude.com/docs/en/build-with-claude/context-windows
- C = Lilian Weng, "LLM Powered Autonomous Agents": https://lilianweng.github.io/posts/2023-06-23-agent

Lesson-wide rules for the writer: definitions come first, then the figure, then examples that get harder, then a short check. Plain, direct tone with no filler and no praise. Short paragraphs. Only the makerspace assistant is used as the example, with no new characters or settings. Practice questions are multiple choice with options of equal length and a different position for the right answer in each. Every question gets feedback on the right option and on each wrong option.

## 1. The win

By the end of this lesson you can explain what sits in an agent's context window at each step, what carries over between steps and between sessions, and when to use retrieval or notes as the assistant's memory.
This is what you need to decide what the makerspace assistant keeps in its context, what it saves between visits, and how it finds the right page in a long manual, all without overspending the model budget.

## 2. Where the learner starts

Riley knows the agent loop at a high level (record 0002) and that a model takes text in and writes text out one token at a time (record 0001). Riley has heard "token" and "context window" but cannot say what they limit or why they affect cost. Riley has not met memory or retrieval. Riley has not yet been checked on two points: that every loop step is a separate model call, and that the program runs the tools. This lesson tests the first point in the warm-up and builds on it.

New words, one per section at most, in this order: token, context window, context rot, compaction, notes (persistent memory), retrieval (up front versus just in time). "Attention budget" appears once, inside the context rot section, as the source's name for the cause. "Sub-agent" is only named in the summary as the next lesson's topic.

## 3. The running example

The makerspace assistant, which answers from machine manuals, checks the booking calendar, books equipment time, and should remember each student's training status between visits. Introduce it in the opening in two sentences. The request that every section reuses is the one from record 0002: "Is the laser cutter free on Friday?". Later sections extend that same request: the student then asks how to change the lens (manual question), and returns next week (new session). Use only this system and this request family, with no other scenario.

Optional analogy, at most one, in section 7 only: a Minecraft hotbar and inventory is what the model holds now, and a chest back at base is the notes file. Say right away what each part stands for. Drop it if it takes more than two sentences.

## 4. Sections

Word budgets count everything the learner reads, including captions and feedback. Total target is about 3,050 words, which matches the 100 words per minute rule in LESSONS.md and leaves the rest of the 30 minutes for figures, six checks and one open question.

### Opening and warm-up (250 words)
- Title, "30 minutes", the win sentence (section 1), the mission tie, a two-sentence introduction of the assistant.
- Warm-up recall (record 0002), answer revealed on demand: "In the agent loop, who runs the calendar tool, the model or your program? And is each step a new model call?" Model answer: the program runs the tool, the model only asks for it; each step is a separate model call. This sets up section 3, where it matters.

### Section A. Tokens and the context window (400 words)
- Idea: the model can only work with a limited amount of text at once.
- Plain first: the model reads everything you hand it from scratch each time, and there is a cap on how much you can hand it.
- Then the name: **token**, a chunk of text, often a word or part of a word (the writer states this as the general definition and gives no ratio). **Context window**: all the text the model can reference when answering, including its own reply (B). Context in A: "the set of tokens included when sampling". It differs from the training data: it is the model's working memory (B). Cost: usage is billed in tokens, so a bigger request costs more (B notes billing by input and output tokens; do not state prices).
- A picture: Figure 1, one horizontal bar labelled "context window" divided into blocks: system prompt, tool definitions, conversation so far, tool results, room for the reply. Caption: notice that the reply is inside the bar too, and that the bar has an end.
- A check: "Which of these counts toward the window?" Options: only the student's question; the question and the model's reply; everything sent plus the reply; the manuals in the library. Right answer: everything sent plus the reply. Catches: "only the question I typed" (B: system prompt, messages, tool results and tool definitions all count). Wording keeps the options the same length.
- Words: 400

### Section B. What fills the window as the loop runs (450 words)
- Idea: each step sends the whole history again, so the window grows and so does cost.
- Plain first: for "Is the laser cutter free on Friday?", the model has no memory between calls. The program must resend the whole conversation each time.
- Then the name: no new term. Use "turn" and "tool result" only as already-known words. Facts from B: each turn's input is all the previous history plus the new message, and the output becomes part of the next input. Tell the learner this is why a step is a separate call (links to the warm-up).
- A picture: a step table (Table 1) for three loop steps of the Friday request, with columns: Step, what is sent, approximate size as "small / bigger / biggest" (no invented token counts). Rows: 1 question and tool definitions; 2 plus the model's calendar request plus the calendar result; 3 plus the model's final answer. Caption: notice that nothing is dropped, every row contains the rows above it, and that the tool definitions are re-sent every time.
- Then a harder example in the same section: the student asks "How do I change the lens?" and the model fetches a full manual chapter. One tool result now dwarfs everything else. Point: the largest items in the window are usually tool results.
- A check: "The assistant makes 5 calls in a request. How many times is the first user message sent to the model?" Options 1 / 2 / 5 / 0 with brief wording. Right answer: 5. Catches: "sent once and remembered" (the model keeps nothing between calls).
- Words: 450

### Section C. More text is not better: context rot (300 words)
- Idea: a full window works worse, not just costs more.
- Plain first: a person asked to find one line in a pile of 200 pages will miss more than in a pile of 5.
- Then the name: **context rot**: as the token count grows, accuracy and recall fall (B, A). A names the cause as a finite "attention budget" the model spends across everything in the window; so it is a resource to spend carefully (A). Do not explain the transformer mechanism (out of scope).
- Picture: none needed; a two-column "helps / hurts" mini table is optional. Prefer a single sentence on the budget link: more tokens means higher cost and lower recall, so budget cuts both ways.
- A check: "The assistant's answers get worse after pasting all 12 manuals into the window. Best explanation?" Options: the model forgot its training; the window is full of text that dilutes what matters; the manuals were in the wrong format; the model needs more output tokens. Right: diluted. Catches: "more context always helps". Also have the feedback add that cached tokens still occupy the window (B), so caching saves cost and does not fix this.
- Words: 300

### Section D. Between steps: keep it small (compaction) (350 words)
- Idea: when the history gets long, the agent shrinks it and continues.
- Plain first: summarize the first hour of a long meeting and carry only the summary forward.
- Then the name: **compaction**: summarizing the contents and starting a new window with the summary (A). Mention clearing old tool results as the simplest version (B, "tool result clearing"). Name the risk: a summary can lose a detail that later matters (A frames this as the art of choosing what to keep). Do not describe beta APIs.
- A picture: Figure 2, before and after: a long bar of the history is replaced by a short bar made of "summary + last few messages". Caption: notice what is kept (decisions, open issues, the student's request) and what is dropped (the full 20-page chapter).
- A check: "After compaction, the assistant forgets the student wanted Friday. What went wrong?" Options about the summary leaving out the key fact; the window was too large; the tool failed; the model ran out of tokens in training. Right: the summary dropped it. Catches: treating compaction as lossless.
- Words: 350

### Section E. Between sessions: notes (400 words)
- Idea: the window is wiped when a session ends, so anything that must survive goes in a file or database the program reads back.
- Plain first: the assistant sees Riley's student next week as a stranger unless something was written down.
- Then the name: **notes** (structured note-taking): the agent writes notes saved outside the window and reads them back later (A). In C's vocabulary: short-term memory is the context window, finite; long-term memory is an external store the agent can query. Also say that the model does not remember anything itself; the program must save and load the notes, same point as the warm-up. Include the optional hotbar and chest analogy here, two sentences.
- A picture: Figure 3, two boxes left and right, "Session 1 window" and "Session 2 window", with a file in the middle labelled "training-status notes". Arrows: write at end of session 1, read at start of session 2. Caption: notice that nothing crosses between windows except through the file.
- Difficulty step: ask what goes in the notes for the makerspace: training status per student (kept), the full text of the laser manual (not kept, it is already in the manuals), and a raw chat transcript (too large). The learner sorts three items in a quick check.
- A check: "Which of these belongs in the saved notes?" Options: the whole chat from last visit; "Student passed laser safety on 3 Oct"; the laser cutter manual text; the system prompt text. Right: the training status line (position other than first). Catches: "save everything" and "the model remembers by itself".
- Words: 400

### Section F. Finding the right page: retrieval (400 words)
- Idea: the manuals are far too long to keep in the window, so the assistant brings in only the page it needs.
- Plain first: you do not read the whole manual to find the lens-change page; you look it up in the index and open that page.
- Then the name: **retrieval**: loading just the relevant pieces into the window. Two ways, from A: **up front**, relevant text is found and added before the model starts (A mentions embedding-based retrieval; say only that it matches text by meaning and that the details come in a later lesson, since RESOURCES.md notes a gap on chunking and embeddings), and **just in time**, the agent keeps lightweight handles such as file names and loads the text itself with a tool when needed. A also describes a hybrid: some up front for speed, more explored as needed. C: the long-term store is queried with fast retrieval.
- A picture: Table 2 comparing up front and just in time with rows: when the text is loaded; what the window holds at the start; the risk; fit for the makerspace. Caption: notice that just in time keeps the window small but costs extra loop steps. Keep each cell under 10 words.
- Check, harder: "A student asks about the 3D printer's nozzle size. The assistant loads the manual list, picks the printer manual, then loads one section. Which approach is this?" Options: up front; just in time; compaction; notes. Right: just in time. Catches: confusing retrieval with notes or compaction.
- Words: 400

### Section G. Worked example and faded practice (300 words)
- Worked example (about 150 words, steps shown): the assistant gets "Book the laser Friday at 2 and tell me how to change the lens." Step table with five columns of steps: (1) window starts with system prompt, tools, question and notes read from file; (2) calendar call, result added; (3) just-in-time load of the lens section only; (4) book call, final answer; (5) write the new booking and training check to notes. Each row says what is in the window and what is saved outside it.
- Faded task (about 150 words): the learner fills the blanks for a similar request: "Is the 3D printer free Saturday, and do I still need training?" with three prompts: what is loaded at start, what is retrieved, what is written to notes. Solution on demand.
- Words: 300 (overlaps with the open question below; the open question's words are included in this section)

## 5. The open-ended question (one only)

Placed at the end of section G, answered before the summary.

Question: "The assistant's window is almost full in the middle of a long booking session. In two sentences, say one thing you would do to shrink it and one risk of doing that."

Model answer to reveal: "Summarize the older messages into a short summary and keep only the last few messages and the current request, which is compaction. The risk is that the summary drops a detail, such as the day the student asked for, so the assistant gives a wrong answer later."

A good answer contains:
- one named shrinking action (compaction, or clearing old tool results);
- one specific risk, which is losing a detail the later steps need;
- no claim that the model keeps the old text by itself or that a bigger window removes the problem.

The wording asks for exactly one action and one risk, so one kind of answer fits.

## 6. Summary and next step (200 words, already counted in the total below)

- Summary lines, 3 to 5: the window holds everything sent plus the reply and is resent each step; it is finite and works worse when overfull; compaction shrinks it within a session; notes carry facts between sessions; retrieval brings in only the needed page, up front or just in time.
- Prompt: "In your own words, explain to a teammate why the assistant needs both retrieval and notes, using one thing from the makerspace for each." Answer on demand: retrieval is for large reference text (manuals) that is looked up per question; notes are for small facts about the student that must survive between visits.
- Misconceptions to name in the lesson, each once in its section: the model remembers previous calls by itself (B); more context is always better (B, A); cached tokens do not count (B); compaction is lossless (A).
- Next lesson could cover: how a retrieval index finds the right page in the manuals (chunking and embeddings), or when to split the work across sub-agents with their own clean windows (A). Only name sub-agents here; do not explain them.
- Go further: A as primary; B and C as the other cited sources; no community has been vetted in RESOURCES.md, so state none or suggest none. Close with the reminder that Riley can ask questions in chat and that a short quiz is ready.

## 7. Word budget

| Part | Words |
|---|---|
| Opening and warm-up | 250 |
| A. Tokens and the context window | 400 |
| B. What fills the window | 450 |
| C. Context rot | 300 |
| D. Compaction | 350 |
| E. Notes between sessions | 400 |
| F. Retrieval | 400 |
| G. Worked example, faded task and open question | 300 |
| Summary, explain prompt, go further, closing | 200 |
| Total | 3,050 |

Pacing: the hard parts get the most room. B (the history is resent each step) and E and F (two different outside stores) are the sections a beginner stumbles on, so each has a figure or step table and a check, and B comes straight after the first definitions.

Facts the writer must not invent: no token counts, prices or window sizes for the learner's model, and no claim that any product does a given thing. Tie each claim to A, B or C as marked above.
