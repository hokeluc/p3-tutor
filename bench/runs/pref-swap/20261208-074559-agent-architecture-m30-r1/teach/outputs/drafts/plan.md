# Plan: lesson 0001, context and memory (objective O3)

- File: `lessons/0001-context-and-memory.html`
- Meta: `p3-minutes` = 30, `p3-objective` = O3
- Text budget: about 3,500 visible words (bench range 2,700 to 6,750). About 22 minutes of reading; the other 8 minutes go to the figures, five checks, the faded practice and the open question.
- Tone (from `PREFERENCES.md`): big picture first, short paragraphs, friendly and kind, a little funny. After every explanation, one **"Like I'm five:"** line (one or two short sentences, counted in each budget). Kind feedback on every check ("Easy mistake, and here's why...").

Source keys used below. Every claim marked with a key must be cited with a link right after it in the lesson.

- **[CE]** Anthropic, "Effective context engineering for AI agents": https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary source)
- **[CW]** Claude docs, "Context windows": https://platform.claude.com/docs/en/build-with-claude/context-windows
- **[MEM]** Anthropic, "Managing context on the Claude Developer Platform": https://claude.com/blog/context-management
- **[CR]** Anthropic, "Introducing Contextual Retrieval": https://anthropic.com/news/contextual-retrieval

---

## 1. The win

By the end of this lesson you can say, for one request to the makerspace assistant, what the model sees on each call, why each extra call costs more than the one before, and what the assistant should save between visits and fetch from a manual instead of loading the whole thing.
This is the third "success looks like" line in Riley's mission ("decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual"), and it ties straight to the sponsor's small model budget.

## 2. Where the learner starts

- Knows: a model takes text in and writes text out, a token at a time, and knows only its training plus the text it is given (record 0001). Can trace the agent loop for "Is the laser cutter free on Friday?" (record 0002).
- Does not know: what a token or context window limits, or why they affect cost (`NOTES.md`). Not yet confirmed: that every step of the loop is a separate model call (record 0002). Has not met memory or retrieval.
- New words, one per section: **context**, **token**, **context window**, **input tokens**, **memory** (a notes file), **retrieval**. Riley has *heard* "token" and "context window", so those sections fix a fuzzy word rather than introduce a strange one.

## 3. The running example

Introduce once, in plain words, right after the opening, before anything uses it:

> Your team's makerspace assistant runs on a tablet at the front desk. A student, Maya, types: "Can I use the laser cutter Friday at 3, and do I need training first?"
> The assistant has three tools you already know from the agent-loop lesson: `check_calendar` (is the machine free?), `search_manual` (find a passage in the machine manuals) and `check_training_record` (has this student done the safety training?).
> The laser cutter manual is long, about as long as a short novel.

Every section reuses Maya's request. Section 5 brings Maya back the next week (same scenario, second visit). The faded practice uses a different student request at the same desk, so it is a new case of the same scenario, not a new setting.

Fixed, made-up numbers used throughout (the lesson must say they are round numbers for easy arithmetic, not real measurements):

| Piece of text | Tokens |
|---|---|
| Instructions + three tool descriptions (sent every call) | 2,000 |
| Maya's question | 50 |
| Each tool request the model writes | 50 |
| Calendar result | 300 |
| One manual passage (from `search_manual`) | 600 |
| Training record result | 100 |
| The whole laser cutter manual | 40,000 |

Analogies, one per idea at most, each after the real thing is named: a game NPC who forgets you every time you walk away (section 1), a game save file (section 5), searching a game wiki instead of reading all of it (section 6). Do not keep writing inside the analogy after it is explained.

---

## 4. The sections

### 0. Opening and warm-up (220 words)

- Title, "30 minutes", the win sentence, the mission tie (from part 1).
- The running example box (part 3).
- Big-picture map in one line, since Riley wants the big picture first: "The model forgets everything between calls. So your program decides, every single call, what to show it. That choice sets both how smart it acts and what you pay."
- Warm-up (spaced recall from records 0001 and 0002; answers revealed on click; not the same as quiz 0001 items):
  1. "Where does everything the model knows come from?" Answer: what it learned in training, plus the text it is given in this call.
  2. "In the agent loop, who actually runs `check_calendar`: the model or your program?" Answer: your program; the model only writes a request naming the tool.

### Section 1. The model forgets between calls, so the program re-sends everything (350 words)

- **The one idea:** each step of the loop is a brand-new call, and the model sees only what the program sends in that call, so the program sends the whole story so far every time.
- **Plain first:** For Maya's question, the loop calls the model four times. On call 2, the model has no recollection of call 1. Your program has to hand it Maya's question again, plus what the model asked for, plus the calendar result. Then call 3 gets all of that again, plus the next result. Analogy after the plain version: a video-game NPC who forgets you the moment you walk away, so you have to show them your whole quest log every time you talk to them. (Your program = the player holding the quest log; the model = the NPC.)
- **Then the name:** **context**: everything the model is given in one call. The source defines it as "the set of tokens included when sampling" from the model [CE]; keep the quote for section 2, where "token" is defined, and here say "everything sent in one call". Detail: each call's input holds all the previous conversation plus the new message, and the model's reply becomes part of the next call's input [CW].
- **Like I'm five:** "The model is like a friend with no memory. Every time you talk, you re-tell the whole story from the start."
- **A picture (Figure 1, inline SVG, vertical layout for phones):** four stacked bars, one per call, each bar taller than the last. Segments labelled: "instructions + tools", "Maya's question", "request 1", "calendar result", "request 2", "manual passage", "request 3", "training record". An arrow from "your program" into each bar.
  Caption: "Notice that nothing is removed between calls. Each bar is the previous bar plus the newest step, and the program sends the whole bar every time."
- **A check (multiple choice, four options of equal length):** "On call 3, how does the model know what the calendar said on call 2?"
  - Right: "The program put the calendar result into the text it sent for call 3."
  - Wrong option to catch: "The model remembers it from call 2, since it is the same chat." (the core misconception; feedback: each call starts from zero; the chat only *looks* continuous because the program re-sends it)
  - Other distractors: "It calls `check_calendar` again on its own to find out." / "It guesses from Maya's question, which mentions Friday at 3."
- **Words:** 350

### Section 2. Tokens are how context is measured (250 words)

- **The one idea:** the size of the context, and the bill, are counted in small pieces of text, so "how much text" really means "how many pieces".
- **Plain first:** You already know the model writes one small piece of text at a time (record 0001). It also reads in those pieces. Maya's 13-word question becomes a handful more pieces than that, because long or rare words get split.
- **Then the name:** **token**: a small piece of text, a word or part of a word, that the model reads and writes. Now give the source's definition of context: "the set of tokens included when sampling" [CE]. Detail: providers count both the size limit and usage in tokens; every response reports how many tokens the request used [CW]. Do not give a words-to-tokens ratio (no source in our set supports an exact figure); say the split in the figure is illustrative.
- **Like I'm five:** "Tokens are the LEGO bricks of text. The model reads and builds with bricks, and you pay per brick."
- **A picture (small inline figure, not a full SVG):** Maya's question with token boundaries shown as alternating light shading, labelled "illustrative split; real splits depend on the model".
  Caption: "Notice that common short words are one token each, and a long word like 'makerspace' may be cut into pieces."
- **A check (true/false with feedback):** "True or false: a 40,000-token manual takes up the same room in the context whether or not the model needs it for this question."
  - Right: True. Feedback: tokens are counted on everything sent, useful or not.
  - Wrong answer to catch: "False, the model only counts the parts it reads closely." (people assume the model skims for free)
- **Words:** 250

### Section 3. The context window is the size limit, and everything counts (350 words)

- **The one idea:** there is a cap on how many tokens one call can hold, and every kind of text in the call, including the answer, counts toward it.
- **Plain first:** Picture one call for Maya as a backpack with fixed space. Into it go: your instructions, the three tool descriptions, the conversation so far, every tool result, and room for the answer the model is about to write. If you stuff the whole laser cutter manual in, it takes space on every call.
  (The backpack is the plain image here; it is the one analogy for this idea, so say right away: backpack = one call, its space = the limit.)
- **Then the name:** **context window**: the most text, counted in tokens, the model can take into account in one call, including its own response [CW]. Details, all [CW]:
  - What counts: the system prompt (your instructions), every message including tool results, and the tool definitions; the output counts too.
  - Sizes: current Claude models have windows of 200,000 or 1,000,000 tokens depending on the model. State it once; do not list models (side detail).
  - Overflow: if the input alone is bigger than the window, the request is rejected with an error ("prompt is too long").
  - Bigger is not automatically better: as the token count grows, the model gets worse at finding and recalling what is in there [CW][CE]. Say this plainly; do not introduce the term "context rot" in the main text (one term per section). The writer may put the name in a margin note for the curious.
- **Like I'm five:** "The model has a backpack. It can only carry so much, and the fuller it gets, the harder it is to find your snack."
- **A picture (Figure 2, inline SVG):** one horizontal bar = the window, split into labelled blocks: "instructions", "tool descriptions", "conversation", "tool results", "room for the answer". A second bar below with a huge "whole manual" block squeezing the rest.
  Caption: "Notice that the answer needs room too, and that a pasted manual crowds out everything else on every call."
- **A check (multiple choice):** "Which of these does *not* use up space in the context window for Maya's call?"
  - Right: "The data the model was trained on months ago." (training is separate from the window [CW])
  - Wrong option to catch: "The three tool descriptions you wrote." (Riley may think tool descriptions are setup, not text; feedback: they are sent as text on every call)
  - Other distractors: "The calendar result from the call before." / "The answer the model is writing now." (make all four the same length)
- **Words:** 350

### Section 4. Every call pays for everything in it, so cost grows with each step (500 words; the hardest section and the longest)

- **The one idea:** you pay for the input tokens of every call, and since each call re-sends the whole history, a four-call request pays for the early text four times.
- **Plain first:** Walk the step table slowly, one call per row. Call 1 sends 2,050 tokens. Call 2 sends those again plus the model's request and the calendar result. By call 4, the instructions have been paid for four times. Then rerun the same table with the whole manual pasted into the instructions.
- **Then the name:** **input tokens**: the tokens you send in a call, which you are billed for, separately from the tokens the model writes. Detail: the conversation history that is sent back each turn is billed as input tokens, "like the rest of the conversation history" [CW]. Do not quote any prices (side detail, and they change); speak only in token counts.
- **Like I'm five:** "It's like a taxi that charges you again for every block you've already driven, each time you add a stop."
- **A picture (Table 1, the step table, built from the part-3 numbers):**

  | Call | What is new in this call | Input tokens this call | With whole manual pasted in |
  |---|---|---|---|
  | 1 | Instructions + tools (2,000), Maya's question (50) | 2,050 | 42,050 |
  | 2 | + request 1 (50), calendar result (300) | 2,400 | 42,400 |
  | 3 | + request 2 (50), manual passage (600) | 3,050 | 43,050 |
  | 4 | + request 3 (50), training record (100) | 3,200 | 43,200 |
  | **Total** | | **10,700** | **170,700** |

  (Checked: 2,050 + 2,400 + 3,050 + 3,200 = 10,700; each call +40,000 gives 170,700, about 16 times more.)
  Caption: "Notice two things: each row is the row above plus the new step, and pasting the manual adds 40,000 tokens to every row, not just once."
- Close the section with one sentence pointing ahead: there are three ways to shrink these numbers: send only the manual page you need (section 6), keep a short note instead of old history (section 5), and clear out old tool results the model no longer needs. For the last, one sentence with the figure from the source: in one long test, clearing stale tool results cut token use by 84% [MEM]. No more detail on it.
- **A check (numeric, immediate feedback):** "Suppose the model asks for one more tool on call 4, and that tool returns 200 tokens. How many input tokens does call 5 send?"
  - Right: 3,450 (3,200 + 50 for the request + 200 for the result).
  - Wrong answer to catch: 250 (only the new text; feedback: the program re-sends everything, see Figure 1). Also give feedback for 3,400 (forgot the model's own request also goes back in).
- **Words:** 500

### Section 5. Between visits, nothing is kept unless your program saves it (400 words)

- **The one idea:** when a session ends, its context is gone; to "remember" Maya next week, the program must write a short note somewhere it controls and load it into the context at the start of her next visit.
- **Plain first:** Next Friday Maya comes back: "OK, I did the training. Book me in." A new session starts with an empty context. Unless your program saved something last time, the assistant has never heard of her. The fix: at the end of the first visit, the program writes a small note ("Maya: training booked for Wed; wants laser cutter Fri 3pm"); at the start of the next visit, it reads that note and puts it into the context. Analogy after the plain version: a game save file. The game world does not remember you; the save file does, and the game loads it when you start.
- **Then the name:** **memory**: information saved outside the context window, in files or a database you control, and loaded back in when needed. Details:
  - The memory tool stores files "in a dedicated memory directory stored in your infrastructure", they persist across conversations, and it works client-side through tool calls, meaning the model asks and your program does the reading and writing [MEM]. Tie to record 0002: same pattern as every other tool.
  - The structured note-taking idea and the Pokémon story: an agent playing Pokémon kept notes such as "for the last 1,234 steps I've been training my Pokémon in Route 1, Pikachu has gained 8 levels toward the target of 10", which let it keep going across many context resets [CE]. Quote it; it fits Riley's love of games without bending.
  - Keep notes short: a note of a few lines costs a few tokens per call; Maya's whole chat history from last week would cost far more, on every call (link back to Table 1).
  - Caution, one sentence: what is saved about students is personal data; the team should save only what the assistant needs, such as training status. (Common sense; no citation needed; keep it to one line.)
- **Like I'm five:** "The model forgets you when you leave. So the assistant writes you a sticky note and reads it next time you come in."
- **A picture (Figure 3, inline SVG, a two-session timeline):** Session 1 box (context fills up) → arrow "save note" → a file icon labelled `students/maya.md` → arrow "load note" → Session 2 box (starts with only instructions + the note). Between the boxes a gap labelled "context wiped".
  Caption: "Notice that the only thing crossing the gap is the note, and that your program writes it and reads it, not the model's own memory."
- **A check (multiple choice):** "Maya's second visit: the assistant greets her with 'Welcome back, your training is done!' What made that possible?"
  - Right: "The program loaded her saved note into the new session's context."
  - Wrong option to catch: "The model remembered her from last week's conversation." (same misconception as section 1, now across sessions)
  - Other distractors: "The model was retrained overnight on last week's chats." / "The context window kept last week's chat inside it."
- **Words:** 400

### Section 6. Retrieval: fetch the right page, not the whole manual (400 words)

- **The one idea:** instead of loading a long manual into every call, the program splits it into small passages ahead of time and, when needed, finds and sends only the few passages that match the question.
- **Plain first:** Maya asks whether the laser cutter needs training. The answer sits in one paragraph of a 40,000-token manual. Instead of sending the whole thing, `search_manual("laser cutter training requirement")` returns the best-matching 600-token passage. Analogy: searching the game wiki for "Ender Dragon" instead of reading the whole wiki before every fight.
- **Then the name:** **retrieval**: looking up and loading only the relevant pieces of a large source into the context at the moment they are needed (often called retrieval-augmented generation, or RAG). Detail as a step table, because it has stages [CR]:

  | Step | When | What happens |
  |---|---|---|
  | 1. Chunk | Once, ahead of time | Split each manual into passages, usually no more than a few hundred tokens |
  | 2. Index | Once, ahead of time | Build a search index over the passages (by meaning and by exact words) |
  | 3. Search | Each question | Find the passages that best match the question |
  | 4. Add to context | Each question | Put only the top passages into the call |

  Two more points:
  - Just-in-time: agents can keep lightweight pointers, such as file paths or links, and load the content with a tool only when it is needed; a hybrid is common, where a small, always-needed file goes in up front and the rest is searched [CE]. For the assistant: makerspace rules up front, manuals by search.
  - Honest exception: if the whole knowledge base is under about 200,000 tokens, you can put all of it in the prompt and skip retrieval, and prompt caching makes that cheaper [CR]. Say that the team should check the real size of their manuals, and with a small budget, remember Table 1: everything included is sent on every call. (Do not explain caching; one clause.)
- **Like I'm five:** "Don't carry the whole library. Just bring the one page you need."
- **A picture:** the step table above (it is the figure for this section). Caption: "Notice that steps 1 and 2 happen once, before any student asks anything; only steps 3 and 4 happen per question."
- **A check (multiple choice):** "When does the assistant split the laser cutter manual into passages?"
  - Right: "Once, ahead of time, before any student asks a question."
  - Wrong option to catch: "Every time a student asks, right before the search runs." (mixes the one-time stages with the per-question ones)
  - Other distractors: "Never; the model reads the full manual and picks a page." / "Only when the manual is too big for the context window." (equal lengths)
- **Words:** 400

### 7. Misconceptions where they bite (200 words)

Short box, one tempting idea per line with why it is tempting and why it is wrong, each tied to the running example:

1. "A bigger context window solves memory." Tempting: more room sounds like more memory. Wrong: the window is wiped between sessions, every token in it is paid for on every call, and recall gets worse as it fills [CW][CE].
2. "The chat remembers me, so the model does." Tempting: chat apps look continuous. Wrong: the program re-sends the history each call (section 1) [CW].
3. "Paste the whole manual to be safe." Tempting: nothing gets missed. Wrong for this budget: 170,700 vs 10,700 tokens in Table 1, and the key paragraph is harder to find in a crowded context [CE]. Mention the under-200k exception from section 6 in one clause.

Like I'm five (one line for the box): "Bigger backpack, same forgetful friend."

- **Words:** 200

### 8. Worked example, then faded practice (450 words)

**Worked example (about 220 words):** "Design the context for Maya's second visit." Four numbered steps, each one or two sentences, with the answer shown:

1. What goes in every call? Instructions + tool descriptions (2,000 tokens) + makerspace rules file (small, always needed, loaded up front).
2. What is loaded from memory at the start? Maya's note (training done Wed; wanted laser cutter Fri 3pm), about 40 tokens. Not last week's full chat.
3. What is fetched only if needed? A manual passage via `search_manual`, only if she asks a machine question. This visit she does not, so nothing is fetched.
4. What is saved at the end? Update the note: "Booked laser cutter Fri 3pm." Then the session's context is thrown away.

End with the token count for call 1 of this visit, worked out in one line (2,000 + 40 + her message 30 = 2,070), so Riley sees how small a remembered student is.

**Faded practice (about 230 words, answers on click):** A new student, Jordan, at the same desk: "What filament temperature does the 3D printer need, and am I allowed to use it yet?" Jordan has never visited before.
Steps 1 and 3 are given; Riley fills in 2, 4 and the number:

1. Every call: instructions + tools (given).
2. Loaded from memory at the start: ____ (answer: nothing, Jordan has no note yet; the program may still use `check_training_record` for the training question).
3. Fetched: one 3D printer manual passage on filament temperature via `search_manual` (given).
4. Saved at the end: ____ (answer: a short note, for example "Jordan: not yet trained on 3D printer; asked about filament temp").
5. Number: if call 1 sends 2,050 tokens, and the model then asks for `search_manual` (50) and gets a 600-token passage, how many input tokens does call 2 send? ____ (answer: 2,700).

- **Words:** 450

## 5. The open-ended question (150 words including model answer and rubric)

One question, placed after the faded practice:

> A teammate proposes: "So the assistant remembers students, let's save every student's full chat history forever and paste all of it into every request." Maya has already visited ten times.
> **In two sentences, say what goes wrong with this plan and what the assistant should save instead.**

Model answer (revealed on click): "Each visit's history makes every call bigger, so Maya's eleventh visit pays for all ten old chats on every single call, the cost keeps growing, and the model gets worse at finding what matters and could eventually hit the context window limit. Instead, the program should save a short note of the facts that matter, such as her training status and bookings, and load only that at the start of each visit."

A good answer contains:
- the history is re-sent and paid for on every call, so cost grows (section 4);
- it can crowd or overflow the window, or make recall worse (section 3);
- the fix is a short saved note with only the needed facts, loaded at session start (section 5).

## 6. Summary and next step (230 words, including Go further and Closing)

**Summary (four lines):**
- The model forgets between calls; your program re-sends everything it should see, every call.
- Context is measured in tokens, the context window caps it, and everything you send counts.
- Each call pays for all its input tokens, so long histories and pasted manuals multiply the bill.
- Between visits, save a short note and load it back (memory); for manuals, fetch only the matching passage (retrieval).

**Like I'm five:** "Forgetful friend, small backpack, pay per brick: so bring a sticky note and the one page you need."

**Explain it in your own words (prompt):** "Before moving on, explain to a teammate in three sentences why the makerspace assistant should not paste the laser cutter manual into every request, and what it should do instead. Then check yourself against section 6."

**Next lesson:** workflows versus agents (O4): which parts of the assistant, such as booking a slot, should be a fixed sequence of steps rather than a loop the model steers. Alternative if Riley prefers: writing a good description for `search_manual` (O2), since retrieval only works if the model knows when to call it.

**Go further:** primary source [CE] first, with one line on why ("the best single read on context as a limited budget"); then [CW], [MEM], [CR]; community: the Hacker News discussion of the context-engineering article (from `RESOURCES.md`) for practitioners' trade-offs.

**Closing:** a friendly reminder that Riley can ask follow-up questions in the chat about anything unclear, and that a short quiz on this lesson is ready when they are.

---

## Budget

| Part | Words |
|---|---|
| 0. Opening, running example, warm-up | 220 |
| 1. The model forgets; the program re-sends (context) | 350 |
| 2. Tokens | 250 |
| 3. Context window | 350 |
| 4. Cost grows each call (input tokens), hardest | 500 |
| 5. Memory between visits | 400 |
| 6. Retrieval | 400 |
| 7. Misconceptions | 200 |
| 8. Worked example + faded practice | 450 |
| Open-ended question | 150 |
| Summary, explain-back, next, go further, closing | 230 |
| **Total** | **3,500** |

Figures: Figure 1 (growing calls), token split (small), Figure 2 (window bar), Table 1 (cost step table), Figure 3 (two-session timeline), retrieval step table. Checks: five multiple-choice / true-false / numeric checks, one faded practice, one open question. None reuse quiz 0001 items, and none should become items of the quiz for this lesson.

## Revisions after focus review

- Section 4: add a ~150-word subsection "Deciding what stays between steps": clearing old tool results (placeholder instead of the calendar result; call 4 = 2,900 not 3,200) [MEM] with the 84% figure, and compaction (summarise history near the limit) [CE]. ELI5 line plus one extra worked-example step.
- Section 7: drop misconception 2 (already tested twice).
- Section 6: replace most of the "honest exception" bullet with ~80 words on contextual chunks ("From the laser cutter manual, training section: ...") [CR], quoting the 49% (5.7% to 2.9%) drop in top-20 retrieval failures exactly; keep the under-200k clause.
- Section 5: add the design choice: program saves fixed fields itself vs model decides via a memory tool [MEM]; fixed fields are safer and cheaper for training status.

## Notes for the writer

- Section 4 is the hardest; keep its table and number check, and do not trim it to save words elsewhere.
- All token numbers are invented for easy arithmetic; say so once, near the running example, and once in the Table 1 caption.
- Don't name real 3D printer or laser cutter brands, prices or model lists.
- The "Like I'm five" lines count toward each budget; keep each to one or two short sentences.
