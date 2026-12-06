# The loop and stopping conditions are solid; the model running tools itself is still a misconception

On quiz 0001 (s1), Riley identified the agent loop as what makes an agent and picked a step limit for a stuck loop. Riley also believed the model runs the tools itself (M4), counting 1 model call instead of 4, and that the model remembers earlier sessions on its own (M3).

**Evidence:** quiz 0001, submission s1: q1 and q3 correct; q2 and q4 wrong (M4); q5 partial (no why); q6 partial (M3).

**Implications:** Rebuild the picture that the model only writes text and the program runs each tool, one model call per input. Memory is not automatic, which leads into the context and memory topic.
