---
status: active
---

# Quiz 0001: prediction cost solid, training step and regression still shaky

Joe knows brute-force KNN computes one distance per training point for each query, and that classification is a majority vote of the k neighbors.
He still believes KNN builds a decision boundary at training time (M1), and he thinks KNN regression takes the median of the neighbors' targets instead of the mean.

**Evidence:** quiz 0001, submission s1: q2 correct; q1 wrong (picked the decision boundary, M1); q3 partial (vote right, "median" for regression wrong).

**Implications:** Next sessions should target lazy learning (fit() only stores the data) and mean-based KNN regression, then build on his correct per-query cost to cover total time and space cost.
