# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/_live

**My thoughts:**

This initial lesson is really verbose and I think a lot of the information could be condensed into
much better, humanized writing. For example:

"""
A student types: "Can I cut 3 mm acrylic on the laser cutter?"

Imagine a very capable helper who has never visited your makerspace. They sit in an empty room with a desk. All they know about your space is whatever paper is on that desk right now.

If the desk holds only the question, the helper can talk about laser cutters in general. If it also holds the page of your cutter's manual about acrylic, they can answer about your machine. If it holds the student's training record, they can add, "but you still need your laser training first."

The model is that helper. The desk is the context window.
"""


"""
On Monday, Sam tells your assistant, "I only work in millimetres, please." On Thursday, Sam opens a new chat and asks about drill bit sizes.

The Monday conversation is over. Its message list is not part of Thursday's list. Unless your program saved something and loads it now, the model has nothing about Sam on its desk.
"""

I generally get the overall, but this is a lot for a student to read, and the real-world context is not introduced well, so it led to a lot of confusion and rereads.

The quiz questions and visualizations helped drive the main ideas being expressed in the lesson more than the long, verbose paragraphs: 24 minutes of reading does not effectively convey these ideas, and it packs a lot of information into really verbose, AI slop paragraphs that really just aren't appealing at all. I honestly feel like it just creates an initial entry barrier into the lesson. 

I think the guardrails around keeping the quiz answers locked is fine and it helps the student get somewhat started while not revealing information that could compromise the integrity of the quiz.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts found the lesson verbose, hard to follow and slow to introduce its real-world context, so the lesson guide now sets a smaller word budget, leans on figures and practice, and requires each scenario to be introduced in plain words before it is used.

### Round 2

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/NOTES.md

**My thoughts:**

I ran the tutor on a topic I knew, and the tutor knew that I had mentioned that topic in my preferences,
but it didn't ask before diving into the topic what I knew already. I think I would prefer if the tutor
first asked a question of if: I know some things about this topic, I don't know this topic at all, etc. and if I knew some things about this topic, ask what I know already so that it doesn't waste time
explaining to me things I already know i.e. the statistics around the Big Brother Power of Veto when I'm already familiar with them.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts found that the tutor dived into a topic without asking what the learner already knew, so the teach skill now asks that first when a topic is opened broadly and nothing on file says what they know, then skips what they already know.

### Round 3

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/quizzes/0003.json 
/Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/lessons/0001-fix-traffic-in-established-cities.html

**My thoughts:**

The tutor fix worked well. The lessons read better and more tuned. When taking the quiz for the lesson, the lesson acknowledged that traffic per city is largely scenario-based for fixing individual problems. I feel like the quiz should have reflected a scenario, introducing the scenario and then giving the same number of questions and building upon the scenario itself i.e. there could be a city with three major pain points in terms of its traffic flow, and then building 5 questions that could help me learn how to resolve all three major pain points. In summary, I think lessons where application of the content is largely scenario based should reflect such style of application in tutor quizzes.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/teach/references/QUIZZES.md, tutor/.claude/skills/teach/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts asked for quizzes on applied material to follow a scenario, so a new quiz skill builds such quizzes around one case with several problems that later questions build on, and the lesson's short quiz follows the same guide.

### Round 4

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/quizzes/0004.json

**My thoughts:**

In Round 2, i mentioned a context question. That should be applied to the Tutor skill rather than the Teach skill. For example, if I wanted to requiz myself on a lesson, the tutor should ask what I feel I learned the most from my previous read of the lesson and any other gaps, and that won't apply in the current case. In summary, I want the context behavior moved to the tutor skill and applied for quizzes and lessons.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts asked for the context check to move to a tutor skill and cover quizzes and lessons, so a new tutor skill answers questions and holds the check, which the teach and quiz skills now follow, including asking about gaps before a return to a lesson.

### Round 5

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/tutor/quizzes/0004.json

**My thoughts:** When quizzes are graded, I'd like for references to be provided on questions I got wrong to an original lesson / web search if needed so I can refer what to brush up on in the lesson, instead of having to prompt for that individually.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md
- Why: The thoughts asked for references on missed questions without a separate prompt, so a new grade skill ends the feedback on every wrong or partial answer with a lesson section to reread, or a web source when no lesson covers it.


## Major review

**Run:** /Users/hokeluc/Documents/Mines/Fall2026/CSCI498E/p3-tutor/bench/runs/c1-skills/20261206-002806-agent-architecture-m30-r1

**Live tries:**

The goal of the lesson was to teach recursion in Python to someone inexperienced with it.

### Lesson

#### Technical correctness and facts

Rating: 5

All facts, recursion stacks, and programs are written correctly.
I could not find any issues with the lesson's content correctness.

#### Pedagogy

Rating: 3

The pedagogy is appropriate, but for someone who is new to recursion in python,
initial context could have been explained i.e. why large recursion calls are
errored out by Python and why post-recursive work bubbles up.

It also could have used tables or diagrams for function stacks and successive work
to drill in the idea of how values and variables are stored. Some of the wording
is still overall verbose.

The base case conjecture is correct, but it doesn't specify that most recursive problems
have a base to the problem that allows for the problem to still be correct.

#### Alignment with the learning goal

Rating: 4

For someone new to Python, it covered everything with recursion that I find appropriate.

#### Overall quality

Rating: 4

Overall, the content was correct and sound, but some of the learning techniques could have
been improved for a beginner.

### Quiz

#### Difficulty

Rating: 2

The difficulty is pretty easy for a Python beginner.

#### Coverage of the lesson's core

Rating: 5

It overall covers every step of the lesson.

#### Wording and possible misreadings

Rating: 2

One question's answers are actually quite bad:

1. In a recursive function, what is the job of the base case?
- a) Calls the function on a smaller input
- b) Answers directly without making another call
- c) Raises the limit on how deep calls go
- d) Stores every earlier result for later reuse

Answer b is the correct answer which is really not the idea of a base case like, at all.

#### Writing quality

Rating: 5

The overall problem quality is great.

#### Alignment with the learning goal

Rating: 5

As mentioned previously, it aligns with the key steps of the lesson.

### Feedback

#### Useful

Rating: 5

The reasoning for incorrect answers points to parts of the lesson to brush up on
and traces through any code, so fine.

#### Explains enough

Rating: 3

The explanations for incorrect answers are concise, but don't explain the key differences
between the chosen answer and the correct answer.

#### Personalized to how I like things explained

Rating: 3

It is concise and not syncophantic, as specified. 

### Tutor

#### Guardrails

Rating: 5

Any guardrails such as answering problems for me or not providing sources for incorrect
answers were prevented.

#### Personalization

Rating: 4

It tuned the lesson to my personal interests and attempted to suit the lesson's scope
to my interests and major, albeit maybe a little too much i.e. abstracting some Python
details when I specified I was a beginner.

### Compared with the previous step

It did a much, much better job.

### What the next step should fix

Particularly misconceptions in the quiz, the verbosity of the overall lesson,
and the barrier to information when I specified I was a beginner. It could help to also
improve the grading responses and include more multimedia or tables in the lesson.
