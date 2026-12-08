# Plan: lesson 0001, objective O3 (context and memory in an agent), 30 minutes

File to write later: `lessons/0001-context-and-memory.html`, with `p3-minutes` = 30 and `p3-objective` = O3.
Target: about 3,400 visible words (the bench needs 2,700 to 6,750). The rest of the 30 minutes goes to three figures, two tables, seven quick checks, a faded practice and one open-ended answer.

Source keys used below for citations:
- [CE] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [CW] https://platform.claude.com/docs/en/build-with-claude/context-windows
- [MSG] https://docs.claude.com/en/docs/build-with-claude/working-with-messages
- [MEM] https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [CR] https://www.anthropic.com/engineering/contextual-retrieval

---

## 1. The win

By the end of this lesson you can take any piece of information the makerspace assistant needs, say where it should live (in the context for this step, in a document store it searches, or in a saved note), and explain what that choice costs in tokens.
This is the third "success looks like" item in the mission: deciding what the assistant keeps in context, what it saves between sessions, and how it finds the right page in a long manual, while staying inside a small model budget.

## 2. Where the learner starts

Riley knows a model takes text in and writes text out one token at a time (record 0001), and can trace the agent loop: the model asks for an action, the program runs it, the result goes back, repeat (record 0002).
Riley has heard "token" and "context window" but cannot say what they limit or why they drive cost, and has not met memory or retrieval. Record 0002 flags as unchecked whether Riley sees that every loop step is a separate model call; this lesson depends on that, so the warm-up checks it.

New words, one per section: **stateless**, **context window**, **input tokens**, **context rot**, **memory** (external), **retrieval**, **notes** (a memory file). "Token" gets a one-line plain recap in section 3, since it was only mentioned in passing before.

## 3. The running example

The makerspace assistant from the mission. Introduce it once, in plain words, in the opening:

> A student, Sam, messages the assistant on Tuesday: "Can I book the laser cutter Friday at 3 pm, and what power setting should I use for 3 mm plywood?" The assistant has three tools: `check_calendar`, `search_manuals` (the laser cutter manual alone is about 200 pages), and `check_training_record`. Sam comes back next week with a new question, and the assistant should already know Sam finished laser cutter training.

Every section reuses Sam's Tuesday request and Sam's return next week. No other characters.
No hobby analogies: a Minecraft "inventory vs. chests" comparison is tempting for section 5 but would bend the idea (opening a chest costs nothing, while copying text into context costs tokens every call), so section 5 uses the everyday case of a desk, a library and a personal notebook. Reality-TV and music comparisons would not fit without bending either.

---

## 4. Sections

### Opening and warm-up (200 words)

- Title, "30 minutes", the win sentence, the mission tie (two sentences).
- Introduce Sam's request (the block above).
- Warm-up recall, answer revealed on demand: "Sam's request makes the assistant call three tools and then answer. How many separate times is the model called?" Answer: four; each step is its own call. (Different stem from quiz 0001 q4; do not reuse that wording.)

### Section 1: The model remembers nothing between calls (300 words)

- **Idea:** the model keeps nothing from one call to the next; the program sends the whole conversation again every time.
- **Plain first:** The model is like someone with no memory at all. Before every question, the program reads out the whole conversation so far, from the start. Step 3 of Sam's request only "knows" what the calendar said because the program pasted the calendar result back in.
- **Then the name:** **stateless**. The Messages API keeps no conversation state; your code sends the full history with each request [MSG]. Link back to record 0002: the program runs the tools, and the program also owns the history.
- **A picture:** none here; the step table in section 3 shows it.
- **A check (MCQ, 4 options, equal length):** "At step 3 of Sam's request, where does the model's knowledge of the calendar result come from?" Correct: "The program included the calendar result in the text it sent." Wrong option to catch: "The model remembered it from its own call a moment ago." Other distractors: "The model ran check_calendar again on its own", "The result was saved into the model's trained weights". Feedback explains each.

### Section 2: The context window is everything the model sees in one call (400 words)

- **Idea:** one call's input is a single bundle of text, and it has a maximum size.
- **Plain first:** List what the program actually sends on Sam's step 3: the instructions written by the team, the descriptions of the three tools, Sam's message, the model's earlier tool requests, the calendar result. That bundle, plus the reply the model writes, has to fit in a fixed amount of space.
- **Then the name:** **context window**: all the text the model can reference when writing a response, including the response itself; the docs call it the model's "working memory", separate from its training data [CW]. What counts: system prompt, every message including tool results, tool definitions, and the output [CW]. If the input alone is larger than the window, the request is rejected with an error ("prompt is too long") [CW]. Sizes: 200k tokens for many models, up to 1M for some [CW]; give the scale only, no model names (vendor comparison is out of scope). Add the primary source's definition: context is the set of tokens included when the model samples its output [CE]. Do not go into tool definitions in depth (not yet taught); one clause saying their descriptions take up space is enough.
- **A picture (Figure 1):** a stacked bar of one call's context window, bottom to top: instructions, tool descriptions, Sam's message, model's tool request, calendar result, the model's reply, then empty space, with a dashed line at the top marked "limit". Caption: "Notice that the reply has to fit in the same window as everything sent in, and that tool results take space like any other text."
- **A check (MCQ):** "Which of these does NOT take up space in the step-3 context window?" Correct: "Manual pages the assistant has not searched yet." Wrong option to catch: "The descriptions of the three tools" (learners assume only the chat counts). Others: "The calendar result from step 2", "The reply the model is about to write".

### Section 3: Every step resends more, so input tokens grow (450 words; hardest section, keeps the step table)

- **Idea:** because the program resends everything, each loop step's input is bigger than the last, and you pay for all of it every time.
- **Plain first:** One-line recap: a token is a chunk of text, roughly a word or part of a word; it is the unit the model reads and the unit usage is measured in. Then: the program adds each new result to the end, so every call carries the whole pile again. The big manual excerpt fetched at step 2 is paid for again at step 3 and step 4.
- **Then the name:** **input tokens**: the tokens sent in on one call. Previous turns are preserved in full, and each output becomes part of the next turn's input [CW]; history kept in later requests is billed as input tokens [CW, billing paragraph under "The context window with thinking"]. No price figures.
- **A picture (step table, labeled "made-up round numbers for illustration"):**

  | Call | What is new this call | Input tokens sent |
  |---|---|---|
  | 1 | instructions + tool descriptions (2,000) + Sam's message (50) | 2,050 |
  | 2 | model's request (60) + calendar result (300) | 2,410 |
  | 3 | model's request (60) + manual excerpt (3,000) | 5,470 |
  | 4 | model's request (60) + training record (200) | 5,730 |
  | Total | | 15,660 |

  Caption: "Notice the 2,000 tokens of instructions are paid for four times and the manual excerpt twice. The total is almost three times the size of the last call."
  (Arithmetic checked: 2,050 + 2,410 + 5,470 + 5,730 = 15,660.)
- **Math note (the learner asked for math to be explained when used):** total input is the sum over calls of everything sent so far, so a long result added early is paid on every later call. One or two sentences, no formula beyond that.
- **A check (numeric):** "Using the table, suppose search_manuals had returned 1,000 tokens instead of 3,000. How many fewer input tokens would the whole request use?" Answer: 4,000 (2,000 fewer on call 3 and again on call 4). Wrong answer to catch: 2,000 (counting the saving once). Feedback names that mistake.

### Section 4: More context is not automatically better (250 words)

- **Idea:** even under the limit, a stuffed context makes the model worse at finding what matters.
- **Plain first:** If the assistant pasted all 200 manual pages into every call, it might fit in a large window, but the line about plywood power would be one sentence among thousands, and the model is more likely to miss it or mix it up.
- **Then the name:** **context rot**: as the token count grows, accuracy and recall drop [CW][CE]. The primary source frames context as a finite "attention budget" that each token draws down [CE]. The rule to take away: aim for the smallest set of high-signal tokens that gets the job done [CE]. The n² pairwise-relationships point [CE] goes only in a margin note, since model-internals math is out of scope.
- **A picture:** none; short section.
- **A check (MCQ):** "A teammate says: 'The window holds 200k tokens and the manual is 150k, so send the whole manual every call.' What is the best objection?" Correct: "Accuracy drops in long contexts, and you pay for it every call." Wrong option to catch: "It cannot fit, so every request would be rejected." (Separates the hard limit from rot and cost.)

### Section 5: Three places information can live (350 words; the connecting diagram)

- **Idea:** information the agent needs is in one of three places, and only one of them is seen by the model right now.
- **Plain first:** Everyday case: working at a desk. What is open on the desk you can read right now, but the desk is small. The library has everything, but you must look something up and carry it to the desk. Your own notebook holds what you wrote down last time. State at once what each stands for (desk = context window, library = document store searched with a tool, notebook = notes the agent wrote), then drop the analogy.
- **Then the name:** **memory** in an agent: information kept outside the context window that the program loads or the agent reads back with a tool. Short-term = what is in context now; long-term = an external store. Cite [CE] for notes kept "outside the context window"; the writer may cite Lilian Weng's overview (listed in RESOURCES.md) for the short-term/long-term split only after opening it in session.
- **A picture (Figure 2, the diagram connecting all the terms, as the learner asked):** center box "context window (this call)" with the model inside; from the left, "Document store (manuals)" with an arrow labeled "retrieval: search, copy the best pieces in"; from the right, "Notes / memory files (training status)" with an arrow labeled "read at start"; a dashed arrow from the center back to the notes labeled "agent writes a note"; under the center box, "program resends all of this each call". Caption: "Notice that the model only ever sees the middle box. Everything else reaches it through the program or a tool, and costs tokens only once it is copied in."
- **A check (MCQ):** "Next week Sam returns. Where must 'Sam finished laser cutter training' be for the assistant to know it?" Correct: "Saved outside the model, then loaded into context." Wrong option to catch: "Nowhere; the model learned it from last week's chat."

### Section 6: Retrieval finds the right page of a long manual (450 words; a process with stages, so it gets a step table)

- **Idea:** for a large body of documents, the program searches it and puts only the few most relevant pieces into context.
- **Plain first:** Sam asks about plywood. Instead of sending 200 pages, the assistant searches the manual, finds the two or three paragraphs about cutting power for plywood, and sends only those. That is what `search_manuals` did at step 2 of Sam's request.
- **Then the name:** **retrieval** (retrieval-augmented generation, RAG). Stages from [CR]:

  | Stage | When | What happens |
  |---|---|---|
  | 1. Chunk | once, ahead of time | split each manual into pieces of a few hundred tokens |
  | 2. Index | once | turn each chunk into an embedding (a list of numbers that captures meaning) and also index its exact words |
  | 3. Search | each question | find the chunks closest in meaning, plus exact-word matches (BM25 handles exact terms such as error codes) |
  | 4. Insert | each question | copy the top chunks into the context for this call |

  Caption: "Notice that stages 1 and 2 cost no model tokens per question; only the chunks copied in at stage 4 do."
  Two nuances, easier to harder: (a) a chunk can lose its surrounding context, such as a paragraph saying "set power to 40%" that does not say which material it means [CR]; (b) if the whole knowledge base is under about 200k tokens (about 500 pages), you can put it all in the prompt and use prompt caching to cut cost [CR]; tie back to section 4 that context rot still applies.
  One plain line on timing from [CE]: retrieving everything up front vs. "just in time", where the agent keeps references such as file names and loads them with a tool only when needed. Describe in plain words; no second section term.
  Writer's note: "embedding" is a supporting word, defined in one parenthesis.
- **A check (MCQ):** "A student pastes error code E-117 from the laser cutter's screen. Which search is most likely to find the right chunk?" Correct: "Exact-word matching, since the code is a rare exact term." Wrong option to catch: "Meaning-based search alone, since it understands questions."

### Section 7: Notes carry memory between sessions (400 words)

- **Idea:** for facts learned during a session and needed later, something writes a note to storage and a later session reads it back.
- **Plain first:** After Sam passes training, something has to write "Sam: laser cutter, trained, 2026-12-01" somewhere that survives after the conversation ends. Next week, before answering Sam, the assistant reads it.
- **Then the name:** **notes** (a memory file). Primary source: structured note-taking, where the agent writes notes kept outside the context window and pulls them back in later, such as a to-do list or a NOTES.md file [CE]; the Claude-plays-Pokémon example, where it tracks progress across many steps and reads its notes again after the context resets [CE]. Memory tool [MEM]: client-side, so the model requests file operations on a `/memories` directory and your application carries them out; the files persist between sessions; the model checks its memory directory before starting a task; your code must validate paths (one clause, as a safety note). Name compaction in one sentence as the within-session cousin (summarizing a conversation near the limit to start a fresh window [CE]); it is not a section term.
  Harder nuance: training status is an official record, so the program can load it from the makerspace's existing database at the start of each session (or via `check_training_record`) instead of trusting a free-form note; free-form notes suit softer facts such as "Sam's last cut burned at 60% power". The writer must present this as a design judgment, not a sourced rule.
- **A picture (Figure 3, a two-session timeline):** Session 1 (Tuesday): read memory (nothing for Sam) -> help with booking -> Sam passes training -> write note. A gap labeled "context is gone". Session 2 (next week): read memory -> note loaded into context -> answer without asking again. Caption: "Notice that nothing crosses the gap except what was written to storage."
- **A check (MCQ):** "Session 2 starts. In what order should the program act?" Correct: "Load Sam's record first, then call the model with it." Wrong option to catch: "Call the model first, and trust it to recall Sam."

### Worked example, then faded practice (400 words, open-ended question included)

- **Worked example (all steps shown), as a table:** where each piece of Sam's Tuesday request lives, with a one-line reason per row (size, freshness, cost, whether it must survive the session):
  - Sam's current message: context.
  - The team's instructions: context on every call (fixed cost, so keep them short).
  - The 200-page manual: document store, retrieved by chunk.
  - Friday's calendar: fetched by tool when asked, never saved by the agent (it changes).
  - Sam's training status: stored record, loaded at session start.
- **Faded practice (reasons removed, solution on demand):** the learner places three new items: (1) the makerspace safety rules, two pages, relevant to almost every question; (2) the fact that Sam's last cut burned the edges at 60% power; (3) the full text of last month's conversations with every student. Model solution: (1) in context every call, small and always needed; (2) a note in Sam's memory file; (3) do not load it; at most keep a short note per student, since loading it all costs tokens every call and adds rot.

## 5. The open-ended question (one, placed after the faded practice; its words are counted in that section)

> Your teammate proposes: "Every time a student messages the assistant, we send the full transcript of all their past conversations plus the whole laser cutter manual, so the model always has everything." In two sentences, name the main problem with this design and say what you would do instead.

- **Model answer:** "Every call in the loop would resend tens of thousands of tokens, so each step costs far more, and the long context makes the model worse at finding the one fact it needs. Instead, retrieve only the relevant manual chunks for each question and keep a short stored record per student, such as their training status, that is loaded at the start of a session."
- **A good answer contains:** (1) cost grows because everything is resent on every call; (2) quality drops with long context (context rot), or the window can overflow; (3) retrieval for the manual; (4) a short stored note or record for per-student facts.
- The wording names the design and asks for one problem plus one alternative, so it leaves room for only one kind of answer.

## 6. Summary and next step (200 words, including Go further and closing)

- **Summary (four lines):** the model is stateless, so the program resends everything each call; the context window is all the model sees in one call and has a hard limit; input tokens, and so cost, grow with every loop step, and long context also hurts accuracy; information lives in context, in a document store reached by retrieval, or in notes that carry over between sessions.
- **Explain it yourself:** "In three sentences, explain to a teammate why the assistant forgets Sam's training unless you design for it, and where you would keep it."
- **Go further:** primary source [CE]; also [CW], [CR], [MEM].
- **Wisdom:** the team's design reviews (from RESOURCES.md): bring Figure 2, filled in for the makerspace.
- **Next lesson:** writing a clear tool description, for example for `search_manuals` (mission item 2), building on the point that tool descriptions take context space on every call.
- **Closing:** ask follow-up questions in the chat; a short quiz on this lesson is ready when they are.

## Word budget

| Part | Words |
|---|---|
| Opening and warm-up | 200 |
| 1. The model remembers nothing (stateless) | 300 |
| 2. Context window | 400 |
| 3. Input tokens grow each step | 450 |
| 4. Context rot | 250 |
| 5. Three places (memory, Figure 2) | 350 |
| 6. Retrieval | 450 |
| 7. Notes between sessions | 400 |
| Worked example, faded practice, open-ended question | 400 |
| Summary, explain-it, go further, closing | 200 |
| **Total** | **3,400** |

Time outside reading: three SVG figures and two tables (about 5 minutes), seven quick checks, the faded practice and the open-ended answer (about 7 minutes).

## Revisions after focus review (apply these over the sections above)

1. Section 5 check becomes: "Which of these costs tokens on the next call?" Correct: the two chunks retrieved from the manual (not the manual in the store, not an unread note).
2. Section 7 check becomes: "Which fact belongs in a free-form note rather than the training database?" Correct: the soft fact (last cut burned at 60% power).
3. Section 3 gains ~150 words on within-session moves [CE]: clearing old tool results after use (lightest compaction) and compaction (summarize near the limit, fresh window, some detail lost). New numeric check: excerpt cleared after call 3, how many tokens saved on call 4? (3,000.) The old numeric check stays.
4. Section 1 shrinks to ~200 words, builds on record 0001; replace the "trained weights" distractor with "The API server kept the conversation and attached it for you."
5. Section 6 adds the contextual-retrieval fix: prepend a short line saying where each chunk comes from before indexing [CR].
6. Drop the Pokémon example; drop the second definition of context in Section 2 (cite [CE] on the one definition); drop the n² margin note.
7. Writing order per section: term and definition first (learner preference), then the Sam illustration, without restating.

## Notes for the writer

- Cite every [key] claim inline with its exact URL. The numbers in the section 3 table are invented and must be labeled so; give no prices.
- Keep multiple-choice options equal in length and vary the position of the correct one.
- Do not reuse quiz 0001 wording, and keep these checks distinct from any future O3 quiz items.
- Out of scope: model-internals math (n² only as a flagged margin note), vendor or model-name comparisons, tool definitions in depth.
