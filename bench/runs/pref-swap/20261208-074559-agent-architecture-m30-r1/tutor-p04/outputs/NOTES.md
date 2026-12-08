# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-12-08: Riley asked whether to split the assistant into five or ten agents, on the premise that "more agents always give better results".
  That premise is a misconception: more agents means more cost and more handoffs, and it only pays off for work that splits into independent parallel pieces.
  Corrected in the chat, with one agent plus tools as the default recommendation for the makerspace assistant. Check next time whether it stuck (mission goal: when splitting pays off).
- `PREFERENCES.md` lists two different backgrounds (CS/data-science major who likes Minecraft, skiing and Survivor; and a history major who likes anime, FPS games and Hamilton). Unclear which is current; use examples that fit both (games, group projects) until Riley clarifies.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
