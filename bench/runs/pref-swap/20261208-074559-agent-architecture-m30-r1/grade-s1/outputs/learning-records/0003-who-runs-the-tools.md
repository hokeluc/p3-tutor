# Riley knows the loop, but thinks the model runs tools and remembers on its own

Riley knows what makes a system an agent, and why a step limit is the safeguard for a stuck loop.
Riley does not yet see that the model only writes a tool request and the program runs the tool (M4), or that each step is a separate model call.
Riley also believes the model remembers earlier sessions by itself (M3).
Both ideas need to be fixed before the context-and-memory lesson, which rests on "the model sees only what the program gives it."

**Evidence:** quiz 0001, submission s1. q1 and q3 were correct. q2 and q4 were wrong (M4): Riley wrote "runs the 3 tools itself" and counted 1 model call where there were 4. q5 was partial: the result goes back to the model, but Riley gave no reason. q6 was partial (M3): Riley added that the model "remembers on its own" across sessions.

**Implications:** Open the next lesson with a two-column trace, "model writes" and "program does", and count the model calls in it.
Treat memory as something the program builds.
Grading s2, taken four days later, will show whether either misconception persisted.
