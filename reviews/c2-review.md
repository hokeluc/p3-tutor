# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261206-002806-agent-architecture-m30-r1

**My thoughts:**

This run did much better than the last step at teaching recursion in Python to a beginner, and I couldn't find any errors in the content. The teaching was weaker; it skipped basics like why Python errors out on deep recursion and how work after a recursive call bubbles back up, it was too wordy, and it needed tables or diagrams of the call stack. The quiz covered the whole lesson but was too easy and had misleading answers, especially the base case question, and the feedback was useful but never contrasted my wrong answer with the correct one. The tutor held its guardrails and fit the lesson to my interests, maybe too much, so the next step should fix the quiz wording, cut the wordiness, cover beginner basics, explain wrong answers better and add more visuals.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts found the quiz too easy and its base case question misleading, so a quiz-reviewer subagent now answers each item blind and checks it against a list built from the c1-skills review before the quiz is finished.

### Round 2

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/c1-skills/20261206-002806-agent-architecture-m30-r1

**My thoughts:**

The overall quiz looks great, although the questions and answers could still be written with more of a humanized voice. I think I'd like to focus on the overall lesson issues next i.e. the improvement of unfamiliar concepts for beginners and more intuitive, familiar ways in explaining concepts. The humanized
voice applies here as well.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts asked for better beginner explanations, more familiar ways into each concept and a more human voice in the lesson, so a lesson-reviewer subagent now reads each draft as a beginner and returns fixes before the quiz is written.

### Round 3

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/_live/20261206-041207-agent-architecture-m30-r1

**My thoughts:**

The feedback on grading looks good, although I'd like to maybe introduce different ways of clarifying the same misconceptions in different ways at the end of the grading feedback portion. We could also double-check that the sources listed for incorrect courses matches the correct misconception to the correct portion of the lesson

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: The thoughts asked to check that each reference matches its misconception and lesson section and to end the feedback with other ways of seeing a misconception, so a grade-reviewer subagent now checks every reference against the lesson and supplies a second angle before the grades are final.


## Major review

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/c2-review/20261206-042638-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

All of the technical facts were correct, and all of the quiz answers match
the knowledge that I have about tool calls, context engineering, etc.
The quiz questions and answers matched the overall lesson's key ideas and definitions.

#### Pedagogy

Rating: 4

The definitions at the start of the lesson help a lot. The running example and use of
flow diagrams i.e. the agent loop and the interactive questions about collecting and
storing user responses into the context/database help cement those ideas.
I thought the lesson was well structured, and from a beginner point of view, really helped
cement a lot of those ideas, although the pace for some topics like the keyword search could
have been a bit too fast. Some of the minor things as figure captions not matching with figures could be improved.

#### Alignment with the learning goal

Rating: 4

As mentioned above, everything covered the overall object of memory and context, but for a beginner
some of the ideas like keyword search, chunking, and RAG systems moved a little bit too fast for a
beginner to understand those concepts appropriately.

#### Overall quality

Rating: 4

I'm really happy with how the lesson is structured!

### Quiz

#### Difficulty

Rating: 3

I think the quiz wasn't too easy for a beginner but hard enough to challenge their problem-solving skills, using the maker space idea that carried throughout the lesson to establish some familiarity.

#### Coverage of the lesson's core

Rating: 5

The quiz covered all parts of the lesson appropriately and succinctly.

#### Wording and possible misreadings

Rating: 3

The quiz wording was more human, concise, and used the scenarios appropriately, although the open-ended question's wording could have been tightened to prevent less open answers.

#### Writing quality

Rating: 4

Noted above - the quiz wording was very human, concise, and succinct. I think personally I could probably tell it would be AI-generated, but I wouldn't have an issue with it.

#### Alignment with the learning goal

Rating: 5

All of the quiz's questions were aligned with the goal of memory and context.

### Feedback

#### Useful

Rating: 4

The quiz seems pretty useful for a beginner to lock down the topics in the lesson surrounding memory, context, retrieval, etc.. although I feel like some of the math questions seem a little trivial.

#### Explains enough

Rating: 5

The quiz's key explains why each answer is right, and the tutor session explained possible misconceptions well.

#### Personalized to how I like things explained

Rating: 3

It was personalized well to my hobbies (i.e. playing Minecraft) but some of the analogies seemed a little unnatural and forced.

### Compared with the previous step

I think this was a decent improvement over the previous step!

### What the next step should fix

I think the lesson could be improved on introducing topics slowly and explaining them in a non-technical fashion first, as well as clearing up some tight wording and ensuring that open-ended questions are worded appropriately and engaging.
