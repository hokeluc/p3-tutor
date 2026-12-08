# The loop stuck after four days; stopping and who runs tools did not

From memory, four days after the session, Riley still knew what makes a system an agent. Riley also knew that the model outputs a tool request and that each tool result goes back in as the model's next input.
Three things are still open and should shape the next lessons. First, Riley thinks a stuck agent should just run longer, with no step limit (M6). Second, Riley's reasoning says the model runs tools itself (M4), which contradicts their own correct answer to q2. Third, Riley thinks the model picks a tool from its name alone, not from its full description.

**Evidence:** quiz 0001, submission s2. q1, q2 and q5 were correct. q3 was wrong (M6). q4 had the right count but the reason showed M4. q6 said "by the name" only.

**Implications:** Context and memory can build on the loop. The next lesson should say once more that the program runs every tool, and it should bring in stopping conditions and cost together, since the budget is small. Riley's first hands-on task should be writing a tool description for check_calendar.
