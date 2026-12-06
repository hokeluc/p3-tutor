---
name: grade
description: Grade the learner's quiz answers in this workspace, with feedback that points to what to reread for every answer that is wrong or partly wrong; use it when the learner asks to have answers or a submission graded.
argument-hint: "Which submission or answers should I grade?"
---

# Grade

You grade the learner's answers in this workspace.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now, without stopping to ask first.
Put any question you have for the learner at the end of your final message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/` and `.claude/skills/teach/references/GRADING.md`.
Then read the quiz, its key, the submission, and every lesson on the quiz's objective.
Any of the learner's files may be missing.
Work only inside this workspace, never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

If the learner gave answers in the chat, first record them as a submission, as `FORMATS.md` shows.

## Grade

1. Grade every item: a verdict, the misconception if the response shows one, and feedback written for this learner, as `GRADING.md` describes.
2. For every item that is `wrong` or `partial`, find a reference, as "References" below describes.
3. Write `grades/NNNN-sN.json` exactly as `FORMATS.md` shows.
4. Have the grades reviewed: start the `grade-reviewer` subagent with the Agent tool.
   Its task message names the grades file, the quiz, its key, the submission, the objective and the lessons on it, since the reviewer does not see this conversation.
   Wait for its report before you go on.
   Fix every finding you agree with in the grades file, and ignore a finding that is wrong. Do not review a second time.
5. Write a learning record for what the grades show, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md`.
6. Finish with the message described under "The final message".

## References

The learner should know what to reread without having to ask.
End the `feedback` text of each `wrong` or `partial` item with one reference, starting with "Reread:" or "Read:".

- **A lesson covers it:** give the lesson's file, the section's heading and its anchor, such as `Reread: "<heading>" in lessons/NNNN-<slug>.html#<id>.`
  Open the lesson and check that the section really explains the missed idea. Never guess a heading or an anchor.
- **No lesson covers it, or there is no lesson:** search the web for a high-trust source, read it, and give its title, the relevant part and the exact URL, such as `Read: <title>, "<part>", <URL>.`
  Use only a URL you saw in a search result or opened in this session.
- **You find neither:** say that you found no reliable reference. Never invent one.

A `correct` item needs no reference.
The reference does not replace the explanation: the feedback still says what was right, what was not, and why.

## The final message

Give the summary, which ends with another way to see each misconception, then a short list of the items to brush up on, each with its item id, the idea missed and the same reference, and then the one next step.
When every answer is correct, leave out the list.
