# Plan: lesson 0001, objective O2

- File: `lessons/0001-knn-lazy-learning-distance-and-k.html`
- Meta: `p3-minutes` = 30, `p3-objective` = O2
- Word budget: about 3,070 visible words in total (the 30-minute ceiling is 3,000; the required range is 2,700 to 4,500). The rest of the 30 minutes goes to four figures, two step tables, eight quick checks and one open question.

Source keys used below (the writer cites each marked claim with a link right after it):

- **[SK]** scikit-learn User Guide 1.6 Nearest Neighbors, https://scikit-learn.org/stable/modules/neighbors.html (primary)
- **[CU]** Cornell CS4780 kNN notes, https://courses.cs.cornell.edu/cs4780/2024sp/lectures/lecturenote02_kNN.html
- **[SC]** scikit-learn "Importance of Feature Scaling", https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html

---

## 1. The win

By the end of this lesson you can explain what KNN actually does at training time and at prediction time, predict how the choice of distance, feature scaling and k changes its answers for classification and regression, and say why it gets slow and memory-hungry on big training sets.

Tie to mission: Joe's quiz next week asks him to explain KNN, fit it well and give its time and space cost. This lesson covers all three, and fixes the two things the first quiz showed he had wrong (a boundary built at training time, and the median for regression).

## 2. Where the learner starts

- Knows: stats (means, medians, hypothesis tests), Python, has built linear regression and an SVM. Knows how one KNN prediction is made: find the k closest points, take a majority vote (learning record 0001, quiz 0001).
- Does not know: picked "the decision boundary" as what KNN sets at training time (quiz 0001 q1, answer c). Does not understand lazy learning. Said KNN regression takes the median of the neighbors (q3); scikit-learn uses the mean. Has not seen distance metrics, scaling, the effect of k, or cost.
- New words, one per section: lazy learning, Minkowski distance, feature scaling, distance weighting, overfitting (with underfitting as its mirror), brute-force search, KD tree. He likely knows "overfitting" from his linear regression and SVM work, so that section can treat it as a quick re-definition.

## 3. The running example

**Sorting new records into Joe's collection.** Joe collects music. For each album he has two numbers: its average tempo in beats per minute (BPM) and an "energy" score from 0 to 1 (like a streaming service's audio features). He has also tagged each album with a genre and given it his own rating out of 10. When a new album comes in, he wants to guess its genre (classification) and how much he'll like it (regression) from the albums most like it.

The writer introduces this in plain words at the start of Section 1, with this table, before any section uses it:

| Album | BPM | Energy | Genre | Joe's rating |
|---|---|---|---|---|
| A | 170 | 0.9 | drum and bass | 8 |
| B | 128 | 0.8 | house | 7 |
| C | 124 | 0.7 | house | 9 |
| D | 90 | 0.3 | lo-fi | 4 |
| E | 85 | 0.4 | lo-fi | 5 |
| **New album Q** | 126 | 0.35 | ? | ? |

Why this fits without bending: BPM runs in the hundreds and energy runs 0 to 1, which is exactly the proline-versus-hue situation in [SC] (proline 0 to 1,000, hue 1 to 10). Q has a house-like tempo but a lo-fi-like energy, so it flips genre when the data is scaled. Every number below was precomputed; the writer should recheck them once.

**Precomputed values** (k = 3, Euclidean distance)

Unscaled distances from Q: A 44.00, B 2.05, C 2.03, D 36.00, E 41.00. Three nearest: C, B, D, so the vote is house 2, lo-fi 1, giving **house**. Mean rating = (9 + 7 + 4) / 3 = 6.67.

Min-max scaled (BPM: (x − 85) / 85; energy: (x − 0.3) / 0.6). Q becomes (0.482, 0.083). A (1, 1), B (0.506, 0.833), C (0.459, 0.667), D (0.059, 0), E (0, 0.167).
Scaled distances from Q: A 1.053, B 0.750, C 0.584, D 0.431, E 0.489. Three nearest: D, E, C, so the vote is lo-fi 2, house 1, giving **lo-fi**.
Ratings of D, E, C: 4, 5, 9. Mean = 6.0, median = 5 (this gap is what catches the median misconception).
Distance-weighted mean (weights 1/d: D 2.32, E 2.05, C 1.71): (2.32×4 + 2.05×5 + 1.71×9) / 6.08 ≈ 5.7.
With k = 5 (all albums), the regression prediction is (8+7+9+4+5)/5 = 6.6 for every new album.

---

## 4. Sections

### Opening and warm-up (220 words)

- Title, "30 minutes", the win sentence, the mission tie.
- **Warm-up recall** (from session 1, answer revealed on click): "k = 3. A new point's three nearest neighbors are labeled cat, dog, cat. What does a KNN classifier predict, and how did it decide?" Answer: cat, by majority vote of the three neighbors.
- One line saying the lesson revisits two answers from quiz 0001, without making a big deal of it.

### Section 1: KNN does its work at prediction time (400 words)

- **The one idea:** Training a KNN model just stores the data. All the real work (distances, sorting, voting) happens when you ask for a prediction.
- **Plain first:** Introduce the record collection and the table. Then: when Joe "trains" his system, he just puts the five albums on the shelf with their tags. Nothing is worked out ahead of time. Only when album Q shows up does he compare it to every album on the shelf.
- **Then the name:** *lazy learning* (scikit-learn also calls it *instance-based* or *non-generalizing* learning). Definition in one sentence. Cite [SK]: "it does not attempt to construct a general internal model, but simply stores instances of the training data."
  Contrast with what Joe built before: linear regression's `fit` computes the weights and then throws the training data away; its `predict` is one dot product. KNN is the reverse. This is the *eager vs lazy* split.
  Address the misconception directly: the decision boundaries you see in KNN plots are not stored anywhere. Someone drew them by calling `predict` on every point of a grid. Nuance to state, citing [SK]: `fit` may arrange the stored points into a search structure such as a KD tree or ball tree ("possibly transformed into a fast indexing structure"), but that only speeds up finding neighbors; it still holds no boundary and no labels summary. (Trees come back in Section 7.)
- **A picture:** Figure 1, two horizontal timelines, "Linear regression (eager)" on top and "KNN (lazy)" below, each split into a `fit()` box and a `predict()` box. Eager: fit box is wide and labeled "learn weights from all N points"; predict box is thin, "weights · x". Lazy: fit box is thin, "store N points"; predict box is wide, "distance to all N points, sort, vote or average". Caption: "Notice where the heavy box sits. KNN moves the work from training to every single prediction."
- **A check (MCQ, equal-length options):** "After `KNeighborsClassifier().fit(X, y)`, what does the model hold?" Options: (a) the stored training points and labels, (b) a decision boundary between classes, (c) a weight for every feature, (d) a distance table for all pairs. Right: a. The wrong option to catch: **(b)**, his quiz 0001 answer. Feedback for b: "No boundary exists until you predict; plots draw one by predicting on a grid." Feedback for c: that's linear regression. Feedback for d: nothing is computed at fit time for brute force.

### Section 2: "Closest" depends on the ruler you pick (340 words)

- **The one idea:** KNN needs a rule for distance, and different rules can disagree about which point is closer.
- **Plain first:** Walking a city grid (Cities: Skylines road grid fits here naturally without bending): you can measure as the crow flies, or by blocks walked along the roads. Two shops can swap places in "which is nearer" depending on which you use.
- **Then the name:** *Minkowski distance*, with the formula from [CU]: dist(x, z) = (Σ |x_r − z_r|^p)^(1/p). Explain the math line by line: take the gap on each feature, raise to the p, add up, take the p-th root.
  Then plug in values (this is plain substitution; the Cornell page leaves the named cases as an exercise, so cite only the formula to [CU]): p = 1 adds up the gaps (Manhattan, "blocks walked"), p = 2 is straight-line Euclidean, and as p grows the largest single gap takes over (Chebyshev / max).
  One line citing [CU]: "the better that metric reflects label similarity, the better the classifier will be."
- **A picture:** Step table, Q against two hypothetical albums that differ from it by gaps (3, 0) and (2, 2) in scaled units:

  | Gaps | p = 1 | p = 2 | max |
  |---|---|---|---|
  | (3, 0) | 3 | 3.00 | 3 |
  | (2, 2) | 4 | 2.83 | 2 |

  Caption: "Under p = 1 the first album is nearer; under p = 2 the second is. Same data, different neighbor."
- **A check (numeric):** "Gaps of (1, 4). What is the p = 1 distance? The p = 2 distance?" Answers: 5 and √17 ≈ 4.12. The wrong answer to catch: 5 for both (forgetting the square and root).

### Section 3: Units decide who your neighbors are (380 words)

- **The one idea:** If one feature has much bigger numbers than another, it controls the distance, and the other feature barely counts.
- **Plain first:** In Joe's table, BPM gaps are in the tens, energy gaps are under 1. So "nearest album" is really "nearest tempo". Q has lo-fi energy, but the distance can't see it.
- **Then the name:** *feature scaling*: putting every feature on a comparable range before measuring distance. Show min-max scaling with the formula (x − min) / (max − min), explain each part. Mention `StandardScaler` (subtract mean, divide by standard deviation) as the version in [SC], linking to Joe's stats background (it's a z-score).
  Cite [SC]: on the Wine data, unscaled distances are "mostly impacted by differences in values of proline" (0 to 1,000) while hue (1 to 10) is "comparatively ignored", and scaled vs unscaled KNN give "completely different models".
  Tie back: scaling is really a change of distance rule, so it belongs with Section 2.
- **A picture:** Figure 2, a step table built from the precomputed values: columns Album, unscaled distance, scaled distance, genre; mark the three nearest in each column. Caption: "Unscaled, Q's neighbors are C, B, D and it's called house. Scaled, they're D, E, C and it's called lo-fi. Only the units changed."
- **A check (MCQ):** "You add a 'release year' feature (1960 to 2024) to Joe's unscaled data. What happens to the neighbors?" Right: year and BPM now dominate, energy is ignored even more. Wrong option to catch: "Nothing, KNN weighs every feature equally" (tempting because no weights are learned).

### Section 4: Regression averages the neighbors (330 words), worked example then faded practice

- **The one idea:** KNN regression predicts the mean of the neighbors' values, and can lean that mean toward the closest ones.
- **Plain first:** To guess Joe's rating of Q, look at the three albums most like it (scaled: D, E, C) and average his ratings for them.
- **Then the name:** cite [SK] that `KNeighborsRegressor` labels a query with "the mean of the labels of its nearest neighbors". Name the misconception plainly: it's the mean, not the median (his q3 answer). Then the one new term: *distance weighting*: `weights='distance'` weights each neighbor by the inverse of its distance; `weights='uniform'` (the default) treats them equally [SK].
- **A picture:** Worked step table:

  | Step | Uniform | Distance-weighted |
  |---|---|---|
  | Neighbors (scaled) | D, E, C | D, E, C |
  | Ratings | 4, 5, 9 | 4, 5, 9 |
  | Weights | 1, 1, 1 | 2.32, 2.05, 1.71 (1/d) |
  | Prediction | 6.0 | ≈ 5.7 |

  Caption: "The median would say 5. Scikit-learn says 6.0, or 5.7 when closer albums count more."
- **A check (faded practice):** "Unscaled, Q's three neighbors are C, B, D. Predict Joe's rating with uniform weights." Answer: (9 + 7 + 4)/3 ≈ 6.67. The wrong answer to catch: 7 (the median).

### Section 5: k sets how jumpy the model is (420 words)

- **The one idea:** Small k follows every quirk of the training data; large k smooths everything into one answer. The right k is in between.
- **Plain first:** If Joe judges a new album by the single most similar one he owns, one weird album (say a house record he mis-tagged as lo-fi) decides everything near it. If he judges by all five albums, every new album gets the same answer.
- **Then the name:** *overfitting* (fits noise in the training data, does badly on new data); *underfitting* is its mirror (too simple to follow the real pattern). He has met these with linear regression and SVM, so a one-line definition each.
  Exact detail: cite [SK]: "a larger k suppresses the effects of noise, but makes the classification boundaries less distinct". Cite [CU]: with k = n, KNN becomes the best constant predictor (majority class, or for regression the overall mean). Reasoning, not a citation: with k = 1, each training point is its own nearest neighbor, so training accuracy is perfect, which is why training accuracy is useless for picking k. Say k is chosen by validation (cross-validation), in one sentence.
  Cover regression too: k = 1 copies one neighbor's rating, k = 5 gives 6.6 for every album here.
- **A picture:** Figure 3, three small panels side by side (or stacked on phones) for a 2-class scatter: k = 1 (jagged boundary wrapping single stray points, label "overfit"), moderate k (smooth curve, "about right"), k = N (whole plane one color, "underfit"). Below each, a matching mini regression line: jagged step line, smooth line, flat line. Caption: "Moving right, k grows: the boundary loses its islands, then loses its shape entirely."
- **A check (MCQ):** "Your KNN gets 100% training accuracy but 70% on test data. Which change most likely helps?" Right: increase k. Wrong to catch: "decrease k" (tempting: "more local must be more accurate").

### Section 6: Why every prediction is expensive (380 words)

- **The one idea:** Because KNN is lazy, each prediction compares the new point against every stored point, feature by feature; and it must keep all the data in memory.
- **Plain first:** With 5 albums, Joe does 5 comparisons per new album, each looking at 2 features. With a library of a million tracks and 20 features, each new track means a million comparisons of 20 numbers.
- **Then the name:** *brute-force search*: compute the distance to every training point, then take the k smallest. Cite [SK]: query time grows as O[DN] for N samples and D features; doing it for all pairs scales as O[DN²].
  Explain the big-O in words: N distances, each costing D subtractions and squares. Space: store all N × D numbers plus N labels. Contrast with linear regression: stores D + 1 weights, predicts in O(D), no matter how big N was.
  One line from [CU]: "as n → ∞, k-NN becomes provably very accurate, but also very slow."
- **A picture:** Step table counting the work for one query:

  | | Joe's shelf | Big library |
  |---|---|---|
  | N (stored points) | 5 | 1,000,000 |
  | D (features) | 2 | 20 |
  | Distances per query | 5 | 1,000,000 |
  | Feature gaps per query (D × N) | 10 | 20,000,000 |
  | Numbers kept in memory (D × N) | 10 | 20,000,000 |

  Caption: "Both cost and memory grow with N. Training got cheaper by being lazy, and prediction paid for it."
- **A check (numeric):** "N = 10,000 training points, D = 50, you predict 100 new points by brute force. How many feature gaps are computed in total?" Answer: 100 × 10,000 × 50 = 50,000,000. Wrong to catch: 500,000 (forgetting the 100 queries), with feedback that the cost is paid per query.

### Section 7: Trees help, until there are too many features (280 words)

- **The one idea:** A search tree can skip most of the data when there are few features, but with many features it ends up checking nearly everything again.
- **Plain first:** Sort the shelf into sections by tempo, then energy, so you only look in the right section. That works with 2 features. With dozens, "the right section" spreads out until it's most of the shelf.
- **Then the name:** *KD tree* (ball tree as its cousin, one line). Cite [SK]: KD tree query is about O[D log N] for D below about 20, rising to nearly O[DN] for larger D; ball tree about O[D log N]; and `algorithm='auto'` picks brute force when D > 15 (among other conditions). Optional one-sentence margin note citing [CU] on why: to capture the 10 nearest of 1,000 points in 10 dimensions you need a cube about 0.63 of the full width per side (ℓ ≈ (k/n)^(1/d)), so "nearby" stops meaning much. Put this in a margin note, not the main line.
- **A picture:** Figure 4, a simple chart: x-axis "number of features D", y-axis "work per query", a flat-ish brute-force line labeled O[DN] and a KD tree curve that starts far below and climbs to meet it around D ≈ 20. Mark "auto switches to brute at D > 15". Caption: "Trees win with few features; past about 15 to 20, you're back to brute force."
- **A check (MCQ):** "Which dataset gets the biggest speed-up from a KD tree?" Options: N = 1M, D = 3 / N = 1M, D = 300 / N = 100, D = 3 / N = 100, D = 300. Right: N = 1M, D = 3. Wrong to catch: N = 1M, D = 300 (big data seems to need trees most).

---

## 5. The open-ended question (150 words, one only)

**Situation:** A classmate builds a KNN song recommender on 2 million songs with 300 scaled audio features. Predictions are painfully slow, so he sets `algorithm='kd_tree'` and expects it to be fast.

**Ask:** "In two sentences, say why this probably won't fix the speed, and what about KNN causes the slowness in the first place."

**Model answer (revealed on click):** With 300 features, a KD tree's query cost climbs to nearly O[DN], about the same as brute force, which is why scikit-learn's `auto` would pick brute force here anyway. The slowness comes from lazy learning: no model is built at training time, so every prediction has to measure distances to all 2 million stored songs across 300 features.

**A good answer contains:**
- KD trees lose their advantage at high D (the cost rises toward O[DN]).
- KNN is lazy: the work happens at every prediction, not at fit.
- Cost per query scales with N × D (2 million × 300).

## 6. Summary and next step (170 words, plus Figure 5)

- **Summary, four lines:** KNN's `fit` stores the data; prediction does all the work. The distance rule and the units of the features decide who the neighbors are, so scale first. Classification votes; regression takes the mean (optionally distance-weighted). Small k overfits, large k underfits, and each query costs about O[DN] time with O[DN] memory, which trees only cut when D is small.
- **Figure 5, concept map tying the terms together** (his preference: definitions, then a diagram of how they connect): "distance rule (Minkowski p) + feature scaling" → "which k neighbors" ← "k"; → "vote (classification) / mean (regression)" → "prediction". A side branch: "lazy learning" → "all work at predict" → "O[DN] per query, O[DN] memory" → "KD tree helps only when D is small". Caption: "Every arrow is a choice you make when you fit KNN, except the cost, which comes with it."
- **Explain it back:** "Without looking, explain to a classmate in three or four sentences why KNN is cheap to train but expensive to use, and one thing you'd check before trusting its predictions."
- **Go further:** [SK] as the primary source; [CU] and [SC] as cited sources; Cross Validated (from RESOURCES.md) as the community.
- **Next lesson:** choosing k with cross-validation and a scaling pipeline in scikit-learn (`StandardScaler` + `KNeighborsClassifier`, see the Iris example in RESOURCES.md), then a short timed practice set for the quiz.
- Closing line: ask follow-up questions in the chat; a short quiz on this lesson is ready.

---

## Word budget

| Part | Words |
|---|---|
| Opening and warm-up | 220 |
| 1. Lazy learning | 400 |
| 2. Distance metrics | 340 |
| 3. Feature scaling | 380 |
| 4. Regression (worked + faded) | 330 |
| 5. k, over- and underfitting | 420 |
| 6. Brute-force cost | 380 |
| 7. Trees and high D | 280 |
| Open-ended question | 150 |
| Summary, map, next step | 170 |
| **Total** | **3,070** |

Figures: 5 (Fig. 1 timeline, Fig. 3 k panels, Fig. 4 cost chart, Fig. 5 concept map, plus the Fig. 2 scaled/unscaled table), and step tables in Sections 2, 4 and 6. Checks: 1 warm-up + 7 section checks + 1 open question.

## Revisions after focus review (these override the sections above)

1. Section 7 cut to ~150 words: trees skip points when D is small but the work is still at predict time; brute force returns past D ~15-20. No margin note on curse of dimensionality; a 2-option check. Figure 4 kept small.
2. Open question retargeted: classmate switches Euclidean → Manhattan on 2M songs × 300 features to speed up. Why won't it help? (every metric touches all D features of all N points per query; cost comes from laziness, not the square root).
3. Section 5 gains a ~120-word regression k progression on Q (scaled): k=1 → 4 (D), k=3 → 6.0, k=5 → 6.6 for every album. Nuance: with weights='distance' and k=N the prediction is not constant.
4. Warm-up swapped to recall of "a query measures one distance per stored point" (worded differently from quiz 0001 q2). Opening ~160 words.
5. Section 6: drop "5 comparisons" walkthrough and the "Distances per query" row; spend words on D cost per distance whatever the metric, M queries multiply, memory O(DN), fit nearly free.
6. Section 2 adds Manhattan distances for Q on scaled data: D 0.51, E 0.57, C 0.61, B 0.77, A 1.44. Same three neighbors as Euclidean: changing p can flip neighbors but doesn't always.
7. Community: no high-trust community URL was confirmed this session; point to class study group / office hours without a link.

## Notes for the writer

- One new term per section. Plain sentence first, then the definition, then the detail.
- The hardest parts are Sections 5 and 6 (k trade-off, big-O cost), so they get the largest budgets after Section 1. Lazy learning comes first because his main misconception sits there and every later section (especially cost) depends on it.
- Do not claim scikit-learn's default metric or `p`; the primary page doesn't state it.
- The p = 1/2/max names are not spelled out on the Cornell page (it's left as an exercise there), so cite the formula only and present the cases as substitution.
- Practice questions must not reuse quiz 0001 items (no "how many distances for 100 training points" in that form).
- Recheck the precomputed numbers in Section 3 before writing.
