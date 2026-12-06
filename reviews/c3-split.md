# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/c2-review/20261206-042638-agent-architecture-m30-r1

**My thoughts:**

I think the context and memory lesson could be improved on introducing topics slowly and explaining them in a non-technical fashion first, as well as clearing up some tight wording and ensuring that open-ended questions are worded appropriately and engaging enough.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts asked for topics to be introduced slowly and in non-technical words first, with better open-ended questions, so a lesson-planner subagent now plans each section as plain first, then the name, with step tables for hard ideas and specified open-ended questions, before anything is written.

### Round 2

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/lessons/0003-hoh-restrictions-and-timing.html

**My thoughts:**

When I specified the building of this lesson, I wanted to go over the Big Brother HOH and I told the tutor that I already knew about the HOH, but I wanted to know more about strategy and a decent chunk of the lesson was how the HOH works and not strategy at all. I'd like to create a step that compares the lessons current knowledge to what a person who's knowledgeable on the things I mentioned would know. So, for example, I know how the HoH works and the math surrounding it, weeks you can play, etc. I would like a subagent or a step to read the lesson and omit or refocus the lesson on parts that aren't already common knowledge with the context given i.e. a reviewer would note that of course the average BB viewer would know you can't win HoH every week.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/focus-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts found that much of a strategy lesson re-taught rules the learner said they knew, so a focus-reviewer subagent now compares the plan with what the learner and an informed person in their position already know, and cuts or refocuses it before the lesson is written.

## Major review

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/c3-split/20261206-054700-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 4

TODO

### Compared with the previous step

The flow of the lesson has improved a lot, compared to the subagent reviewer work last step. For example, the context rot section has really great flow, starts with definitions first, and certainly works through everything at a great pace.

### What the next step should fix

The end lesson in context and memory the lesson outputs is great (i.e. my favorite sections are the context rot and retrieval sections, the latter improving in familiarity and flow), but the teach portion increased token use by 3.1x the c1-skills usage and 1.8x the c2-review usage. I think this could be optimized and some of my previous work could be taken out to optimize token usage while outputting the same level of work i.e. removing redundant checks or keeping solely the major improvements from this round and removing some of the reviewer subagents.
