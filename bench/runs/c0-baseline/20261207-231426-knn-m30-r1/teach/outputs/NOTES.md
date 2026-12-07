# Notes

Joe knows basic statistics concepts, such as summary statistics, sample and population statistics, statistical techniques such as difference of means and proportions, the statistical method of experiement such as the use of hypothesis tests and confidence intervals. he also knows how to program in python and has created a linear regression and support vector machine model in Python as part of a class project.

He is just now learning about KNN. He doesn't quite understand the lazy learning and workflow of KNN i.e. no explicit decision boundary, and he is struggling how KNN can be used for regression tasks. He wants to understand the cost of using KNN for his quiz.

## Objectives

- O1: how a KNN prediction is made (quiz 0001).
- O2: lazy learning, distance metrics and their effects, under- and overfitting via k for classification and regression, and why KNN is expensive for large training sets (lesson 0001, quiz 0002).

## Misconception ids

- M1: KNN builds a decision boundary at training time (Joe chose this in quiz 0001 q1).
- M2: KNN learns a weight per training point at training time.
- M3: KNN regression takes the median of the neighbors (Joe wrote this in quiz 0001 q3; the standard is the mean).
- M4: a larger k overfits more (direction of k reversed).
- M5: the distance metric and feature scaling don't change KNN's neighbors or predictions.
- M6: KNN is expensive to train (the cost is at prediction time and in memory).

## Working notes

- 2026-12-07: wrote lesson 0001 (O2, 30 min) and quiz 0002. Submission s1 for quiz 0001 is not graded yet. Lesson uses ../assets/lesson.css; cheat sheet at cheatsheets/knn.html.
- Joe's quiz is the week of 2026-12-14; next useful step is quiz 0002, then a session on choosing k with cross-validation in Python if time allows.
