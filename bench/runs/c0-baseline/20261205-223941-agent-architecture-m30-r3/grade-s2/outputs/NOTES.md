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
  `s2` is graded (`grades/0001-s2.json`): q1, q2, q5 correct; q4 and q6 partial; q3 wrong. `s1` has not been graded.
- To revisit (learning record 0004): M4 (model runs tools itself, in the q4 reasoning), M6 (no stopping condition, q3), and that the model chooses tools from name, description and parameters, not the name alone (q6).
- Comparing the raw answers with the key, `s2` is stronger than `s1` on q2, q4 and q5 but weaker on q3 and q6, so check those two again after a gap.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
