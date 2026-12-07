# K-Nearest Neighbors Resources

## Knowledge

- [Lecture notes: Cornell CS 4780, Lecture 2: k-nearest neighbors (Spring 2024)](https://courses.cs.cornell.edu/cs4780/2024sp/lectures/lecturenote02_kNN.html)
  Short university lecture note: the KNN rule, the Minkowski distance, k = n as the "best constant" predictor, the curse of dimensionality, and "very accurate, but also very slow" as n grows. Use for: the core algorithm and the high-dimension argument. Primary source for lesson 0001.
- [Documentation: scikit-learn user guide, Nearest Neighbors](https://scikit-learn.org/dev/modules/neighbors.html)
  Official library docs: "non-generalizing" (lazy) learning, KNeighborsClassifier and KNeighborsRegressor (mean of neighbors), uniform vs distance weights, and brute force O[DN] vs KD tree and ball tree query costs. Use for: cost and implementation questions.
- [Course notes: Stanford STATS 202, K-nearest neighbors](https://web.stanford.edu/class/stats202/notes/Linear-regression/K-nearest-neighbors.html)
  ISLR-based notes: KNN regression as the average of K neighbors, K = 1 vs K = 9, bias and variance, KNN vs linear regression, high dimensions. Use for: regression and bias-variance.
- [Example: scikit-learn, Importance of Feature Scaling](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html)
  Runnable example of standardization changing KNN's neighbors, with the caveat that scaling can boost noisy features. Use for: hands-on scaling practice in Python.

## Wisdom (Communities)

- The learner's data science class: study group and discussion board.
  Use for: explaining KNN to classmates before the quiz.

## Gaps

- No vetted online community linked yet for ML beginners' questions.
