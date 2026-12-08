# K-Nearest Neighbors Resources

## Knowledge

- [Docs: scikit-learn User Guide, "1.6. Nearest Neighbors"](https://scikit-learn.org/stable/modules/neighbors.html)
  The official guide: KNN as non-generalizing (lazy) learning, `KNeighborsRegressor` (mean of neighbors, uniform vs distance weights), effect of k, and query cost of brute force O[DN] vs KD tree / ball tree. Use for: cost questions, regression, metrics supported.
- [Lecture notes: Cornell CS 4/5780 "k-nearest neighbors" (Spring 2024)](https://courses.cs.cornell.edu/cs4780/2024sp/lectures/lecturenote02_kNN.html)
  Minkowski distance (p = 1, 2, infinity), the curse of dimensionality with the ℓ ≈ (k/n)^(1/d) argument, Cover and Hart bound. Use for: distance metrics, high dimensions, the math behind "why KNN breaks".
- [Example: scikit-learn "Importance of Feature Scaling"](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html)
  KNN on the Wine dataset with and without scaling gives completely different decision boundaries. Use for: why distance-based models need scaling.
- [Example: scikit-learn "Nearest Neighbors Classification"](https://scikit-learn.org/1.7/auto_examples/neighbors/plot_classification.html)
  Iris example with a StandardScaler + KNeighborsClassifier pipeline. Use for: code pattern for fitting KNN properly.

## Wisdom (Communities)

- Local: Joe's data science class, its study group and office hours
  Use for: checking explanations of KNN cost and choice of k before the class quiz.

## Gaps

- No online community link confirmed yet (searches for a Cross Validated thread on choosing k returned nothing usable). Find one next session.
- No source read yet that walks through choosing k by cross-validation in scikit-learn; needed for the next lesson.
