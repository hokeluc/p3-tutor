# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## Session notes (2026-12-07)

- Still holds the misconception that KNN builds a decision boundary at training time, and extended it: thought this makes KNN prediction fast (just check which side of the boundary a point is on). Corrected: training only stores the data; all the work (distances to every point, pick k nearest) happens at prediction time, so prediction is the slow part. Check next session that "lazy learning" and the train-cheap / predict-expensive cost split have landed.
