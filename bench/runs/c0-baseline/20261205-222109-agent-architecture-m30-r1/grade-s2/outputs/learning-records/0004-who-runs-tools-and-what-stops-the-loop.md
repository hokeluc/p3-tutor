# Open: who runs the tools, and what stops the loop

Riley's spaced attempt at quiz 0001 shows M4 (the model runs tools itself) in the reasoning about a multi-tool run, and M6 (an agent needs no stopping condition) in choosing to let a stuck agent keep running.
Both bear directly on the assistant's design and cost, so revisit them before or at the start of the context and memory lesson.

**Evidence:** quiz 0001, submission s2: q4 ("The model can only run one tool itself each time it's called") and q3 (chose "left to run longer, it will eventually fix the bug"). In q2 of the same attempt Riley correctly chose that the model outputs a request, so the M4 idea is not yet stable.

**Implications:** Check with a fresh trace that labels each step as model or program, and a new stuck-loop scenario. Also check that Riley sees the model choosing tools from their full descriptions, since q6 named only the tool's name.
