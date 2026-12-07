# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## Quiz 0001 (s1) results
- q2 correct: knows a brute-force query computes n distances (one per training point).
- q1 wrong: still picks "decision boundary set at training time" (M1). Lazy learning not yet understood.
- q3 partial: classification = majority vote (right); said regression uses the median of the k neighbors (wrong: it's the mean, optionally distance-weighted).
- Next focus: lazy learning / what fit() stores, KNN regression with the mean, then total time and space cost (O(nd) per query, O(nd) storage).
