# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

2026-12-07 (tutor chat): Joe still thinks KNN builds a decision boundary at training time and so concluded that prediction is fast ("points are on either side of the boundary"). The likely source is his SVM experience. I corrected this: KNN training only stores the data, and each prediction pays the cost (brute force compares against all n training points, about O(n·d)). Not yet confirmed that the correction stuck; check it next session with a retrieval question. Quiz 0001 s1 is submitted but not graded yet.
