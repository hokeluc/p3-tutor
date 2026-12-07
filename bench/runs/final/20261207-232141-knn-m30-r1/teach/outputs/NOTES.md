# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## Tutor's working notes

- 2026-12-07: taught O2 in lessons/0001-what-knn-stores-and-what-it-costs.html (lazy learning, mean-based regression, Minkowski p, scaling, k and over/underfitting, O(DN) cost). Quiz 0002 is ready, not yet taken.
- Quiz 0001 submission s1 also showed he believes KNN regression takes the median (it's the mean by default).
- Misconception ids used in keys/0002.json (key 0001 could not be checked for existing ids):
  - M1: KNN does its work / builds a decision boundary at training time.
  - M2: KNN regression takes the median of the neighbours.
  - M3: the distance metric weighs features fairly without scaling.
  - M4: k = 1 is best because its training error is zero.
- Running example that suits him: his music library (tempo, energy; genre and play count).
- Next up: choosing k with cross-validation; curse of dimensionality.
