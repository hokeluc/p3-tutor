# The program runs the tools; the model only requests them

Quiz 0001 (s1) shows Riley holds the loop's shape (q1) and the step-limit safeguard (q3), and knows the model chooses tools from descriptions (q6). Riley still believes the model runs the tools itself (M4), so counts one model call for a three-tool run (q4) and thinks the model opens the booking system (q2). Riley also thinks the model remembers earlier sessions on its own (M3), and could not say why results go back to the model (q5).

**Evidence:** quiz 0001, submission s1, items q2, q4, q5, q6.

**Implications:** Fix M4 before context and memory: every step is a separate model call and the program does the running. Introduce memory as something the program saves and re-inserts, to correct M3. Submission s2 (spaced retake) is still ungraded.
