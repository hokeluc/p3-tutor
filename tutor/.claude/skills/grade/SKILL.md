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

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`.
Never read anything in `keys/`: the answer key is for the `grader` subagent alone, and a key in this conversation can leak into the feedback.
Any of the learner's files may be missing.
Work only inside this workspace, never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

If the learner gave answers in the chat, first record them as a submission, as `FORMATS.md` shows.

## Grade

1. Start the `grader` subagent with the Agent tool.
   Its task message names the submission file, since the grader does not see this conversation, and nothing else about the quiz: leave out your own guesses about the answers.
   Wait for its report.
   It grades every item, finds a reference for each one that is wrong or partial, and writes `grades/NNNN-sN.json`, as "References" below describes.
2. Read the grades file it wrote.
3. Write a learning record for what the grades show, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md`.
4. Finish with the message described under "The final message".

## References

The grader follows this section; it is kept here so the final message stays consistent with it.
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
