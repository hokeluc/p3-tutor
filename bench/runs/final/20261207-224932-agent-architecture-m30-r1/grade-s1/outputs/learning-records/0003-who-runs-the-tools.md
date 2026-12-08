# The loop is understood, but Riley thinks the model runs the tools itself

Riley knows what makes a system an agent (the loop), why it needs a hard stop such as a step limit, and that the model picks a tool from its name and description.
Riley still holds M4: they think the model runs the tools itself, so they treat a multi-tool request as a single model call. They also showed M3, thinking the model remembers earlier sessions on its own.
Both misconceptions matter for the next lessons. Cost comes from counting model calls, and memory between sessions is something the program has to build.

**Evidence:** quiz 0001, submission s1: q1 and q3 correct; q2 and q4 wrong (M4, answered 1 model call instead of 4); q5 partial (named what happens to the result but not why); q6 partial (M3).

**Implications:** Before or at the start of the context-and-memory lesson, have Riley write out one request as a numbered list of model calls, showing what each call receives and what the program runs in between.
The context-and-memory lesson should state plainly that each call is stateless. Check s2 to see whether M4 and M3 lasted four days.
