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
  s2 graded on 2026-12-07 (`grades/0001-s2.json`): 3 correct (q1, q2, q5), q3 wrong (M6), q4 partial (M4 in the reasoning), q6 partial (thinks tools are chosen by name alone). See learning record 0003.
  s1 is still ungraded.
- Open misconceptions: M4 (the model runs tools itself; Riley got q2 right but still used M4 to explain q4, so the idea isn't stable yet) and M6 (a stuck loop will fix itself if it runs longer; no stopping rule needed).
  Check both with quick questions before new material. Also show that tool descriptions, not names, drive tool choice.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
