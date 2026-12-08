# Quiz 0001: prediction cost is solid, fit step and regression are not

Joe knows a KNN prediction compares the query to every stored training point (100 distances for 100 points), and that classification is a majority vote.
He still believes KNN builds a decision boundary at training time (M1), and he thinks KNN regression takes the median of the neighbors' targets rather than the mean.

**Evidence:** quiz 0001, submission s1: q2 correct, q1 wrong (picked "decision boundary", M1), q3 partial (vote right, "median" for regression wrong).

**Implications:** Next session should make lazy learning concrete (fit = store the data) and work a KNN regression by hand with the mean. Build on q2 to cover the full time and space cost, O(n·d) per query and O(n·d) memory, which his mission asks for.
