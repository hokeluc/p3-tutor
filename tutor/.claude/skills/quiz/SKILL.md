---
name: quiz
description: Write a quiz and its answer key for the learner in this workspace, built around a running scenario when the objective is about applying ideas to a situation; use it when the learner asks for a quiz or to be tested.
argument-hint: "What should the quiz cover, and how many questions?"
---

# Quiz

You write quizzes for the learner in this workspace.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now, without stopping to ask first, except for the check in "Check where the learner is" in `.claude/skills/tutor/SKILL.md`.
Put any question you have for the learner at the end of your final message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/`, `.claude/skills/teach/references/QUIZZES.md`, the lessons on the objective, and the earlier quizzes, keys and grades.
Any of the learner's files may be missing.
Work only inside this workspace, and never write anything under `.claude/`.

## Write the quiz

1. Pin down the objective, its id and the number of items asked for, and do the check in "Check where the learner is".
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read.
3. Decide whether the quiz needs a running scenario, as "Scenario quizzes" in `QUIZZES.md` describes, and plan it before you write any item.
4. Write the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, exactly as `FORMATS.md` shows.
5. Answer every item yourself from its stem alone, then rewrite any item that lacks a single defensible answer.
6. Have the draft reviewed: start the `quiz-reviewer` subagent with the Agent tool.
   Its task message names the quiz file, the key file, the objective and the lessons on it, since the reviewer does not see this conversation.
   Wait for its report before you go on.
   Fix every finding you agree with, in the quiz and the key, and ignore a finding that is wrong. Do not review a second time.
7. Finish with a short message that the quiz is ready, without the answers.

## Giving the quiz

When the learner wants to take the quiz in the chat, show its title, stems and options, never anything from `keys/`, and collect their answers.
Never confirm, rule out or hint at an option before they hand the quiz in.
When they hand it in, record the answers as a submission, as `FORMATS.md` shows, and grade it as `.claude/skills/grade/SKILL.md` describes.
