# Plan: lesson 0001, objective O3 (context and memory in an agent), 30 minutes

## 1. The win

By the end of this lesson you can look at any step of the makerspace assistant's run and say exactly what is in the model's context on that call, what the program saved from earlier visits, and how the right manual page got there.

Mission tie: this is the third success line in `MISSION.md` ("decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual"), and it is also where the sponsor's budget gets spent, because every call pays for every token it resends.

## 2. Where the learner starts

- Knows: a model takes text in and writes text out, one token at a time, and knows only its training plus the text it is given (LR 0001). Knows the agent loop at a high level and traced one calendar request (LR 0002).
- Does not know: what a token is, or why the context window limits size and cost (NOTES.md, LR 0001). Quiz 0001 shows two wrong beliefs this lesson must correct head-on: the model "runs the tools itself" (s1 q4, s2 q4) and "remembers on its own which tool it picked ... in earlier sessions" (s1 q6). s2 q5 is a good sign to build on: Riley already pictures the result "going back in as the next input".
- New words, one per section: **token**, **context window**, **stateless**, **context rot**, **persistent memory**, **retrieval**. Everything else (embeddings, compaction, sub-agents, prompt caching) stays out of the main line or goes in a margin note.

## 3. The running example

The makerspace assistant from Riley's mission. Introduce it once, in plain words, in the opening:

> A student, Maya, messages the makerspace assistant. The assistant is a Python program that calls a language model in a loop. It has four tools the program can run: `check_training_record(student, machine)`, `check_calendar(machine, date)`, `book_slot(...)` and `search_manuals(query)`. The machine manuals are long PDFs, and the assistant has to know Maya's training status every time she comes back.

Two visits are reused through the lesson:

- **Visit 1 (Monday):** "Book me the CNC router Thursday at 2 pm." The run: call 1 asks for `check_training_record`, call 2 asks for `check_calendar`, call 3 asks for `book_slot`, call 4 writes the answer. (Deliberately different tools and question from quiz 0001 q4, so the lesson does not hand over that quiz answer.)
- **Visit 2 (Friday, new session):** "What feed rate should I use for aluminum on the CNC router?" Needs Maya's saved training status and a manual passage.

Illustrative token sizes, used everywhere and labeled in the lesson as made-up round numbers for the example: system prompt plus tool definitions 1,500; Maya's message 30; each tool request the model writes 50; training result 80; calendar result 150; booking result 60.

Hobby use: one Minecraft comparison in Section 5 only (a world save file is reloaded when you reopen the game; nothing is kept in the running game after you quit). Everywhere else, use the makerspace itself. No Survivor or Cities: Skylines comparisons; they would bend the ideas.

## 4. Sections

Order follows `PREFERENCES.md`: definition first in each section, then a map of how the terms connect (Section 7), then examples from easy to hard (worked example and faded practice).

### Opening and warm-up (200 words)

- Title, "30 minutes", the win sentence, the mission tie, the running example box above.
- Warm-up recall, answers on demand (spacing on LR 0001 and LR 0002; not quiz 0001 items):
  1. "A model writes its answer from two things. What are they?" Answer: what it learned in training, and the text it is given right now. Say this lesson is entirely about the second one.
  2. "Name the steps of one lap of the agent loop." Answer: the model asks for an action, the program carries it out, the result goes back to the model, repeat until a final answer or a limit.

### Section 1: Tokens are the unit the model reads, and the unit you pay for (300 words)

- **The one idea:** text is measured and billed in small pieces, so the size of what you send is a number you can reason about.
- **Plain first:** before the model reads Maya's message, the text is cut into small pieces, often a word or part of a word. The model reads and writes those pieces, and usage is counted in them.
- **Then the name:** **token**. Detail: tokens can be words, parts of words, characters or bytes; how many characters a token covers depends on the model and language, so count with the token counting tool rather than guess [cite: Claude docs Glossary, "Tokens", https://platform.claude.com/docs/en/about-claude/glossary]. Every response reports what the request used in its `usage` field [cite: Context windows docs]. Input tokens and output tokens are counted separately. Do not quote a fixed characters-per-token ratio or any price; the glossary says it varies by model.
- **A picture:** a small strip figure showing "Book me the CNC router Thursday at 2 pm." split into boxes, labeled "illustrative split; real splits depend on the tokenizer". Caption: notice that the unit is smaller than a message, so a long tool result costs more than a short one.
- **A check (MCQ, equal-length options):** "How is the size of a model request measured for limits and billing?" Options: per message sent / per token sent and written / per tool the model uses / per second the call runs. Right: per token. Catches: "per message" (the chatbot-user intuition that one question is one unit).
- **Words:** 300.

### Section 2: The context window is everything the model can see on one call (350 words)

- **The one idea:** on any call, the model sees only what is in that call's input, plus what it is writing, and there is a ceiling on the total.
- **Plain first:** think of one call as a single sheet handed to the model: the assistant's instructions, the list of tools, Maya's message, anything that has come back from tools so far, and room for the reply. If it is not on the sheet, the model cannot use it on that call.
- **Then the name:** **context window**: "all the text a language model can reference when generating a response, including the response itself", a "working memory" that is separate from the training data [cite: Context windows docs]. Detail: everything in the request counts: system prompt, every message including tool results, and the tool definitions; the output counts too [cite: Context windows docs]. The window has a fixed maximum per model (state only that it is fixed and model-dependent; do not list sizes). If the input alone is over the limit, the API returns an error ("prompt is too long") rather than quietly trimming [cite: Context windows docs]. Context, in the primary source's words, is "the set of tokens included when sampling" [cite: Effective context engineering].
- **A picture:** a stacked bar of call 1 of Visit 1: system prompt plus tool definitions (1,500), Maya's message (30), the model's output (50), with the empty rest of the window shown as a long pale bar. Caption: notice that the instructions and tool list take up most of the tokens, before Maya has said anything.
- **A check (numeric):** "A call carries a 1,200-token system prompt, 300 tokens of tool definitions and a 30-token message, and the model writes 200 tokens. How many tokens of the window does the call use?" Right: 1,730. Feedback names the two wrong totals: 230 (forgot that instructions and tool definitions count) and 1,530 (forgot that the reply counts).
- **Words:** 350.

### Section 3: The model is stateless; the program rebuilds and resends the context every call (500 words; the hardest section, so the longest)

- **The one idea:** each step of the loop is a separate, fresh call. The model keeps nothing between calls. The program stores the conversation, runs the tools, appends each result, and sends the whole thing again.
- **Plain first:** the model is like a consultant who forgets the meeting the moment it ends. To get the next answer, someone has to hand over the full meeting transcript again, plus whatever new came in. That someone is the Python program. Name the analogy's parts right away (consultant = model, transcript = message list, the person handing it over = the program) and then drop the analogy.
- **Then the name:** **stateless**. Detail: each turn's input is "all previous conversation history plus the current user message", and the output "becomes part of the input for the next turn"; previous turns "are preserved completely" [cite: Context windows docs]. The program, not the model, runs each tool: the model only writes a request naming the tool and its arguments, and the application runs it and returns a `tool_result` (the memory tool docs state this split for one tool: "Claude requests file operations, and your application runs them" [cite: Memory tool docs]; the glossary notes the model "does not necessarily retrieve the data" itself [cite: Glossary, RAG]). Earlier conversation history is billed again as input tokens on later requests [cite: Context windows docs, Billing bullet under "The context window with thinking"].
- Address the misconception explicitly in a warning-colored aside: "The model runs the tools" and "the model remembers what it did earlier" are tempting because chat apps feel continuous. Show why they are wrong with the table: call 3 knows Maya is trained only because row 3's input contains the training result the program put there.
- **A picture (step table, the centerpiece):** Visit 1, one row per call.

  | Call | What the program sends (input) | Input tokens | What the model writes | What the program does next |
  |---|---|---|---|---|
  | 1 | system + tools, Maya's message | 1,530 | request: `check_training_record(Maya, CNC)` | runs it, gets "trained, Oct 14" (80) |
  | 2 | all of call 1 + that request + result | 1,660 | request: `check_calendar(CNC, Thu)` | runs it, gets "14:00 to 16:00 free" (150) |
  | 3 | all of call 2 + request + result | 1,860 | request: `book_slot(...)` | runs it, gets "confirmed" (60) |
  | 4 | all of call 3 + request + result | 1,970 | final answer to Maya | sends answer, run ends |

  Total input tokens across the run: 7,020, of which 6,000 is the same 1,500-token system prompt and tool list sent four times. Caption: notice that each row contains the whole row above it, and that the fixed part, sent every call, is most of the bill. (Writer: double-check these sums in the lesson; they are 1,530 + 1,660 + 1,860 + 1,970 = 7,020.)
- Mission tie in one line: this is why cost per request grows with the number of steps and with the size of anything that stays in the history.
- **A check (MCQ, equal-length options, right answer not in position A):** "On call 3, how does the model know Maya finished CNC training?" Options: it recalls its own output from call 1 / the program put the call 1 result into call 3's input / it runs check_training_record again by itself / the API keeps call 1 open in the background. Right: the program resent it. Catches: "recalls its own output" (s1 q6 belief) and "runs it by itself" (s1 q4, s2 q4 belief); feedback for each says which line of the table disproves it.
- **Words:** 500.

### Section 4: More context is not free, and not always better (300 words)

- **The one idea:** a bigger input costs more on every call and makes the model worse at finding the one detail that matters, so you put in only what the step needs.
- **Plain first:** if you pasted the whole 300-page CNC manual into every call of Visit 1, the window might still hold it, but the program would pay for those pages four times, and the one line about Thursday bookings would be buried in noise.
- **Then the name:** **context rot**: as the number of tokens grows, the model's ability to recall information from the context goes down [cite: Effective context engineering; also Context windows docs, which use the same term]. Detail: the primary source explains it with an "attention budget": every token can attend to every other token, so n tokens make n² pairwise relationships, and the budget is stretched thinner as n grows [cite: Effective context engineering]. Explain the math in one line for Riley's analytical side: 1,000 tokens give about a million pairs, 10,000 give about a hundred million. A cheap fix the source names: clear old raw tool results the agent no longer needs ("tool result clearing") [cite: Effective context engineering]. Name it only in plain words; do not introduce compaction here.
- **A picture:** none needed beyond a two-row mini table: "tokens n" vs "pairs n²" for 1,000 and 10,000. Caption: notice that ten times the tokens means a hundred times the pairs.
- **A check (MCQ):** "The whole manual set fits in the window with room to spare. What is the main risk of sending it on every call?" Options: the API rejects the request / no risk, since it fits / higher cost per call and weaker recall of details / the model ignores the system prompt. Right: cost and weaker recall. Catches: "no risk, since it fits".
- **Words:** 300.

### Section 5: Memory between sessions exists only if the program saves it and loads it back (380 words)

- **The one idea:** when Maya comes back on Friday, a brand-new run starts with an empty history; anything the assistant "remembers" was written to storage by the program and loaded into the new context.
- **Plain first:** Monday's run ended, and its message list is gone unless the program saved something. If the program wrote "Maya: CNC trained, Oct 14" to a file or database, it can put that line into Friday's context. If it did not, the assistant knows nothing about Monday.
- **Then the name:** **persistent memory** (memory outside the context window that survives between sessions). Detail from the memory tool docs: the model can request file operations (view, create, edit, delete) on a `/memories` directory; the application runs them against storage it controls, such as a per-user directory or database keys; with the tool enabled, the model checks that directory before starting a task, and a later conversation continues from the same memory only when the handler serves the same store [cite: Memory tool docs]. The primary source calls this "structured note-taking": the agent writes notes persisted outside the context window, like a NOTES.md file, and reads them back later; its example is Claude playing Pokémon and keeping notes like "Pikachu has gained 8 levels toward the target of 10" across thousands of steps and context resets [cite: Effective context engineering]. Note for the writer: the training records are the makerspace's own database too; the design choice is whether the program loads them by itself at session start or exposes them as a tool. Mention both in one sentence; do not argue it out.
- **Analogy (one, after the term):** Minecraft does not keep your world in the running game after you quit; it reads the save file when you reopen it. Save file = persistent memory, loaded world = context. Then stop using it.
- Warning aside for s1 q6: "it remembers which tool it picked in earlier sessions" is wrong for the same reason; nothing carries over unless the program stores it. The model's weights do not change from use.
- **A picture:** a two-lane timeline figure: Monday run (context grows, then is discarded at the end) and Friday run (starts empty); an arrow from Monday down into a "memory store (file or database)" box and back up into Friday's first call. Caption: notice that the only bridge between the two runs goes through storage the program controls.
- **A check (MCQ):** "Where does Maya's training status live between Monday and Friday?" Options: in the model, updated after Monday's run / in a context window the API keeps open / in storage the program saved and reloads / nowhere; the model re-derives it each time. Right: storage. Catches: "in the model, updated after Monday's run".
- **Words:** 380.

### Section 6: Retrieval puts the right manual passage into the context when it is needed (380 words)

- **The one idea:** instead of sending whole manuals, the assistant searches them and adds only the few passages that match the question.
- **Plain first:** when Maya asks about feed rates, the program searches the manuals, finds a few short passages about aluminum on the CNC router, and adds just those to the call. The model then answers from text it can actually see.
- **Then the name:** **retrieval** (retrieval-augmented generation, RAG). Detail [cite: Contextual Retrieval]: split the manuals into small chunks, turn each into a representation that can be searched by meaning, store them, and at question time add the closest chunks to the prompt. Search by meaning can miss exact codes; the source's example is an error code "TS-999", which exact-word search (BM25) catches; use both. Chunks can lose their context, like "The company's revenue grew by 3%" with no company named; in the makerspace, a chunk saying "set feed rate to 40%" without naming the machine. If a knowledge base is under about 200,000 tokens (about 500 pages), the source says you can include it whole; tie back to Section 3's table: then it is resent on every call. Two ways to trigger retrieval [cite: Effective context engineering]: the program retrieves up front before calling the model, or "just in time", where the model holds lightweight identifiers (file paths, page references) and asks a tool like `search_manuals` to load data when it needs it; hybrids do some of each. Writer: say chunks are "small"; only say "a few hundred tokens" if the source's wording is confirmed on re-read. Keep the word "embedding" out of the main text, or in a margin note at most.
- **A picture:** a left-to-right pipeline figure: manuals → chunks → search index; Maya's question → search (meaning + exact words) → top 3 passages → added to the call's context → answer. Caption: notice that the model never sees the manual, only the three passages the search picked.
- **A check (MCQ):** "Maya asks what laser-cutter error E-27 means. Which search is most likely to find the right line?" Options: meaning-based search alone, since it is smarter / exact-word search that matches "E-27" / no search; the model knows the codes / sending a random sample of pages. Right: exact-word match. Catches: "meaning-based search alone".
- **Words:** 380.

### Section 7: The map, and sorting the assistant's information (200 words)

- **The one idea:** every piece of information sits in one of three places: in this call's context, in storage between sessions, or in a searchable source fetched when needed. This is the diagram of how the terms connect that `PREFERENCES.md` asks for. No new term.
- **Plain first:** go back to Maya's two visits and ask, for each fact, where it lives and how it gets onto the model's sheet.
- **A picture:** one diagram tying all six terms: the model (stateless) in the middle receiving one context window per call; the program around it, which runs tools, keeps the message list, reads and writes the memory store, and runs retrieval over the manual index; everything measured in tokens; context rot as a note on the window's fill level. Caption: notice that every arrow into the model goes through the program.
- **A check (sorting, the lesson's tangible win):** sort four items into "in context every call", "kept only during this run", "saved between sessions", "fetched when needed": the tool definitions / today's calendar result / Maya's training status / CNC manual page on aluminum feed rates. Feedback for each; catch putting the calendar result under "saved between sessions".
- **Words:** 200.

### Worked example, then faded practice (400 words)

- **Worked example (easy to hard step up):** Visit 2, Friday, memory-tool design. Step table of what is in the context on call 3:
  1. Call 1: system + tools (now including `memory` and `search_manuals`) + Maya's question; model requests `memory view /memories/students/maya.md`.
  2. Program reads the file, returns "CNC: trained Oct 14"; call 2 input = call 1 + request + result; model requests `search_manuals("aluminum feed rate CNC router")`.
  3. Program runs the search, returns three passages with page references; call 3 input = everything above; model writes the answer and cites the page.
  Walk through who did each step (model wrote requests; program read the file, ran the search, rebuilt the input). Note what is not in call 3: Monday's booking conversation.
- **Faded practice:** a new run where Maya asks on Friday to book the laser cutter, which she is not trained on. Tools: memory view, check_calendar. The table has call 1 filled in, calls 2 and 3 with blanks for "what the program adds" and "what the model writes"; Riley fills them and says what the final answer should be. Solution on demand: memory shows no laser-cutter training, so the model should not book; a good final answer says she needs training first. (Writer: whether it checks the calendar first is a design choice; accept either, as long as no booking is made and the program, not the model, runs each tool.)
- **Words:** 400.

## 5. The open-ended question (one) (150 words, including model answer and rubric)

- **Situation:** A teammate says: "The twelve machine manuals together come to about 400 pages, which fits in the context window, so let's paste all of them into the system prompt and skip the search tool."
- **Ask:** "In two sentences, say what goes wrong with this plan and why."
- **Model answer to reveal:** "Every call in a run resends the whole input, so a four-call booking run pays for all 400 pages four times, even when the question needs one paragraph. And the more tokens in the window, the worse the model gets at recalling the one detail that matters, so answers can get less accurate, not more."
- **A good answer contains:** (1) the manuals are resent on every call, so cost multiplies by the number of steps; (2) context rot or weaker recall as tokens grow; (3) optionally, retrieving only the matching passages as the fix. Fitting in the window is not the issue; an answer that says "it would not fit" has missed the point.

## 6. Summary and next step (150 words, including closing)

- **Summary, four lines:**
  1. Models read and write tokens, and every token in the input is counted and billed.
  2. The context window is everything the model can see on one call, instructions and tool definitions included.
  3. The model is stateless: the program runs the tools, keeps the history, and resends all of it every call.
  4. Memory between sessions is storage the program writes and reloads; retrieval adds only the manual passages a question needs.
- **Explain it back:** "Without looking, explain to a teammate why the assistant knows Maya is CNC-trained on Friday, naming who stores the fact and how it reaches the model."
- **Go further:** primary source "Effective context engineering for AI agents"; also Context windows docs, Memory tool docs, Contextual Retrieval, Glossary; community: the Hacker News thread in `RESOURCES.md`. Use only the URLs listed here and in `RESOURCES.md`; add the Glossary URL to `RESOURCES.md`.
- **Next lesson:** keeping long runs lean: compaction, tool result clearing in depth, and sub-agents that return condensed 1,000 to 2,000-token summaries [cite: Effective context engineering]; or, given the budget, a lesson on estimating token cost per request (the gap noted in `RESOURCES.md`).
- **Closing:** reminder to ask follow-up questions in chat, and that a short quiz on this lesson is ready when Riley is.

## Word budget

| Part | Words |
|---|---|
| Opening and warm-up | 200 |
| 1. Tokens | 300 |
| 2. Context window | 350 |
| 3. Stateless calls and rebuilding the context | 500 |
| 4. Context rot | 300 |
| 5. Persistent memory | 380 |
| 6. Retrieval | 380 |
| 7. The map and sorting check | 200 |
| Worked example and faded practice | 400 |
| Open-ended question | 150 |
| Summary, next step, closing | 150 |
| **Total** | **3,310** |

At 150 words per minute that reads in about 22 minutes, leaving about 8 minutes for the step tables, five figures (token strip, window bar, two-run timeline, retrieval pipeline, map) and the practice. It is inside the 2,700 to 6,750-word band the bench accepts for 30 minutes.

## Revisions after the focus review (these override the sections above)

1. Section 4: cut the n² math and mini table (out of scope per MISSION.md); one line only. Replace with tool result clearing in Visit 1: drop the calendar result (150) before call 4 once the booking is confirmed; show the saving.
2. Section 5: add ~120 words with a decision rule: facts the makerspace already owns (training records) are looked up from its database; agent notes are for things nothing else records (preferences, unfinished requests); loading at session start costs tokens every call, a tool costs one extra call only when needed.
3. Section 5: drop Pokémon; makerspace note example instead.
4. Section 5: memory tool detail cut to one line.
5. "Program runs the tools": keep once in Section 3 and in the map caption; no repeats.
6. Section 4 check refocused on which result can be dropped before the final call.
7. Section 1 check refocused on fixed overhead vs Maya's message.
8. Section 2: drop the "sampling" definition.
9. Section 6: drop the revenue example; keep the makerspace one. "A few hundred tokens" is confirmed in the Contextual Retrieval post.
10. Glossary URL: use https://platform.claude.com/docs/en/resources/glossary (the one seen in search results).

## Sources the writer must cite (all opened this session)

- Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (context definition, attention budget, n², context rot, just-in-time retrieval and hybrid, tool result clearing, structured note-taking with NOTES.md and the Pokémon example, sub-agent 1,000 to 2,000-token summaries)
- Context windows: https://platform.claude.com/docs/en/build-with-claude/context-windows (definition, working memory, turns preserved completely, everything counts, overflow error, history billed again as input)
- Memory tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool (client-side, application runs operations, `/memories` mapped to per-user storage, checks memory before a task, persists across conversations)
- Contextual Retrieval: https://www.anthropic.com/engineering/contextual-retrieval?utm_source=tldrai (chunks, search by meaning, BM25 and "TS-999", lost context "revenue grew by 3%", under 200,000 tokens or about 500 pages can go in whole)
- Glossary: https://platform.claude.com/docs/en/about-claude/glossary (tokens; RAG and "the model itself does not necessarily retrieve the data")
