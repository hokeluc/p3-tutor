# Quiz 0001: prediction cost understood; lazy learning and regression still open

Joe correctly counts the distance calculations at prediction time: one per stored training point per test point. But he still believes KNN builds a decision boundary at training time (M1), and he described KNN regression as taking the median of the neighbors' targets rather than the mean.
Next sessions should make lazy learning concrete (training = storing the points) and practice mean-based KNN regression. His grasp of prediction cost is a good base for teaching the time and space cost the mission asks for.

**Evidence:** quiz 0001, submission s1: q1 wrong (chose c, M1), q2 correct, q3 partial (vote correct, median instead of mean).
