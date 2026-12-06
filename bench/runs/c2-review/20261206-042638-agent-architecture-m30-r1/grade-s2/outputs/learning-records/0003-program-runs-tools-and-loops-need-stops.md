# Quiz 0001 (retake): loop and result-feedback understood; two misconceptions still open

Riley knows that the agent loop is what defines an agent, that the model only outputs a tool request, and that the tool result goes back in as the next input. Two things are still shaky: Riley says the model "runs" the tools (M4), and picked "it will eventually fix the bug" for a looping agent (M6, an agent needs no stopping condition). Riley also thinks the model picks tools by name alone, not by the full description.

**Evidence:** Quiz 0001, submission s2: q1, q2 and q5 correct; q4 right number (4) with M4 reasoning; q3 wrong (M6); q6 partial (name only).

**Implications:** Lessons on tools should stress that the program runs tools and calls the model again for each step, that descriptions drive tool choice, and that every loop needs a stopping condition (step limit, cost cap). This matters for the budget too.
