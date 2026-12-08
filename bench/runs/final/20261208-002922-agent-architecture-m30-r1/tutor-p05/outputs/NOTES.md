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
- 2026-12-07: Asked for a PPO derivation and how to train their own model with RL so the makerspace assistant calls tools better.
  Premise corrected: the models behind strong agents do get RL in post-training, but for this project the lever is the tool descriptions, the prompt and evals, not training a model (and training is out of scope in `MISSION.md`, and too costly for the sponsor's budget).
  Gave the clipped PPO objective at an intuitive level only; a real derivation would need policy gradients and probability first, which Riley doesn't have yet (one stats course).
  Watch for the belief that better tool calling means training a model. Offered a lesson on writing tool descriptions (mission goal 2) as the next step.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
