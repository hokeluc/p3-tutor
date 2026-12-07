# K-Nearest Neighbors Resources

## Knowledge

- [Lecture notes: "k-nearest neighbors", Cornell CS 4/5780 (Kilian Weinberger), Spring 2024](https://courses.cs.cornell.edu/cs4780/2024sp/lectures/lecturenote02_kNN.html)
  University course notes covering the kNN rule, Minkowski distance, k = 1 vs k = n, the 1-NN error bound, and the curse of dimensionality with the edge length ℓ ≈ (k/n)^(1/d). Use for: the core algorithm, distance metrics, high-dimensional behaviour.
- [scikit-learn User Guide: 1.6 Nearest Neighbors](https://scikit-learn.org/stable/modules/neighbors.html)
  Official docs. Describes kNN as "non-generalizing" (it stores the training data), regression as the mean of the neighbours' labels, uniform vs distance weights, the effect of k on noise, and the cost of brute force (query O[DN]) vs KD/Ball trees. Use for: cost, regression, practical settings.
- [scikit-learn example: Importance of Feature Scaling](https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html)
  Shows a KNeighborsClassifier on the Wine data with and without standardization, giving very different boundaries. Use for: why scale features before measuring distance.
- [Stanford STATS 202 notes: K-nearest neighbors](https://web.stanford.edu/class/stats202/notes/Linear-regression/K-nearest-neighbors.html)
  Course notes on KNN regression, showing K = 1 fits as rougher than K = 9 and the bias-variance trade-off. Use for: under- and overfitting in regression.

## Wisdom (Communities)

- Cross Validated, the Stack Exchange site for statistics (link not yet verified in a session)
  Moderated Q&A for statistics and machine learning. Use for: checking reasoning about choosing k, metrics and validation.
