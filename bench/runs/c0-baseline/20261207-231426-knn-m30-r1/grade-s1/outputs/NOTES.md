# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## After quiz 0001 (s1)

- Misconception ids in use: M1 = KNN builds a decision boundary at training time; M2 = KNN sets weights for the training points at training time.
- Still shows M1 (picked "decision boundary" as the thing set at training time).
- Knows that prediction compares a test point with every training point (100 distances for 100 training points).
- Knows the majority vote for classification. For regression he said "median"; he needs to learn that the standard is the mean of the neighbors' targets.
- Next: lazy learning made concrete (training = storing the points), KNN regression with the mean, then time/space cost (O(1) training; O(n·d) per prediction; O(n·d) memory) and choosing k / scaling features for "fitting effectively".
