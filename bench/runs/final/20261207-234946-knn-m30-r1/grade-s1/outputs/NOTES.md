# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## After quiz 0001 (s1)

- Solid: a prediction computes one distance per stored training point; classification is a majority vote.
- Open M1: still thinks training builds a decision boundary (picked it on q1). Lazy learning hasn't landed yet.
- New error, no id yet: said KNN regression takes the median of the neighbors; it's the mean (optionally distance-weighted).
- Next: fit = store the data, then a hand-worked k=3 regression, then extend q2 to time O(n·d) per query and space O(n·d).
