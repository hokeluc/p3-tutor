# Plan: lesson 0001, objective O2, 30 minutes

Suggested file: `lessons/0001-what-knn-stores-and-what-it-costs.html`, with `p3-minutes` = 30 and `p3-objective` = O2.

Source keys used below (cite the claim right where it appears, linking the exact URL):

- **[Cornell]** https://courses.cs.cornell.edu/cs4780/2024sp/lectures/lecturenote02_kNN.html (primary)
- **[SKL]** https://scikit-learn.org/stable/modules/neighbors.html
- **[SKL-scale]** https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html
- **[Stanford]** https://web.stanford.edu/class/stats202/notes/Linear-regression/K-nearest-neighbors.html

Anything marked **(derived)** follows from a cited fact by simple arithmetic or reasoning. The writer should show that reasoning in the lesson and should not present it as a quote.

---

## 1. The win

By the end of this lesson you can say what KNN actually does at `fit()` and at `predict()`, predict a number with KNN regression, explain how the distance metric, feature scaling and k change the answer, and work out the time and memory cost of a KNN model.
This covers the things your quiz will ask about: how the algorithm works, how to fit it well, and what it costs in time and space.

## 2. Where the learner starts

Joe is a CS major. He knows basic statistics and Python, and he has built a linear regression and an SVM. He can already walk through a KNN classification prediction: find the k nearest points and take a majority vote.
His quiz 0001 shows two wrong beliefs. He thinks KNN builds a decision boundary at training time, and he thinks KNN regression takes the median of the neighbours. He doesn't yet understand lazy learning, and he hasn't seen how KNN is used for regression.
**New words, one per section:** lazy learning, KNN regression (mean of neighbours), Minkowski distance (with p = 1 Manhattan and p = 2 Euclidean), standardization, overfitting/underfitting, and brute-force search. Big-O notation is familiar to him from CS, so it is not taught.

## 3. The running example

**Joe's music library.** Each song in his collection is a point with two features: **tempo** (beats per minute, roughly 60 to 180) and **energy** (a score from 0 to 1).
Every song carries two labels: a **genre** (house or lo-fi), used for classification, and a **play count** (how many times he has played it), used for regression.
A **new song** he just added has no labels yet, and KNN guesses them from the songs nearest to it.
Introduce the whole example in the opening in three short sentences, before any section uses it. Every section reuses this library and adds no new characters or settings.
Music fits here without bending anything. The two features have very different ranges, and that difference is exactly what section 4 needs.

---

## 4. Sections

### Opening and warm-up (about 260 words)

- Title, "30 minutes", the win, and the mission tie-in from part 1 above.
- The running example in three sentences.
- **Warm-up recall** (spacing, from the first session; answer revealed on demand): "A new song arrives. List the steps KNN takes to guess its genre." Model answer: measure its distance to every song in the library, keep the k closest, and take the majority genre.
- **A picture (map of the lesson, which also connects the terms as PREFERENCES.md asks):** a left-to-right SVG pipeline: `fit(): store the songs` → `new song arrives` → `measure distances (metric + scaling)` → `keep the k nearest` → `vote (genre) or average (plays)`. Below the pipeline, two labels: "k controls under/overfitting" points at the k box, and "N songs × D features controls cost" points at the distance box. Each box carries the number of the section that covers it. Caption: "Everything in this lesson is one box on this line. Notice that `fit()` is the shortest step."

### Section 1: What `fit()` actually does (about 460 words)

- **One idea:** a KNN model does no work at training time. It keeps a copy of the training data and waits for a question.
- **Plain first:** Training KNN on the music library means saving the list of songs with their tempo, energy, genre and play count, and nothing else. No rule or line is worked out. All the work happens when a new song shows up.
- **Then the name:** **lazy learning**: a method that puts off all computation until a prediction is asked for. Then add that scikit-learn calls neighbours methods "non-generalizing" because they "simply 'remember' all of its training data" **[SKL]**.
  - Contrast with what Joe has built. Linear regression's `fit()` computes weights and then throws the data away, while KNN's `fit()` keeps the data and has no weights. (That linear regression stores only weights is general knowledge; keep it to one sentence with no number claims.)
  - **The misconception, named head on (from quiz 0001):** "KNN builds a decision boundary when it trains." Why it's tempting: SVM and logistic regression do learn a boundary, and textbook KNN plots show coloured regions. Why it's wrong: those regions come from asking `predict()` at every pixel of the plot after training. The model never stores a boundary, and the boundary changes as soon as you add one song to the library (derived from "stores instances" **[SKL]**).
  - One margin note: scikit-learn may put the stored data into a KD tree or ball tree to speed up searching **[SKL]**. That is still storing the data, not learning a rule. Section 6 comes back to it.
- **A picture:** a two-column table, `fit()` vs `predict()`, for KNN and for linear regression (rows: "what is computed", "what is kept in memory"). Caption: "Notice which column is empty for KNN, and which is empty for linear regression."
- **A check (MCQ, four options of about equal length, correct answer not in position 1):** "After `knn.fit(X_songs, y_genre)`, what does the model hold?" Options: (a) a boundary separating house from lo-fi songs; (b) a weight for tempo and a weight for energy; (c) every song's features and its genre label; (d) the distance between each pair of library songs. Correct: (c). **Catches:** (a), the quiz 0001 misconception. Feedback also says why (b) describes linear regression and why (d) is never precomputed.
- **Words:** 460

### Section 2: Predicting a number: KNN regression (about 400 words)

- **One idea:** for regression, KNN predicts the average of the neighbours' numbers.
- **Plain first:** To guess how often Joe will play the new song, look at the five most similar songs in the library and average their play counts.
- **Then the name:** **KNN regression**: the prediction is the **mean** of the k neighbours' labels **[SKL]**. Classification votes and regression averages, and the neighbour search before that is identical.
  - **Misconception (from quiz 0001):** "KNN regression takes the median." The scikit-learn default is the mean **[SKL]**. A median-based version is possible to write by hand, but it is not what the standard algorithm or the library does.
  - One short paragraph on weights: `weights='uniform'` (the default) counts every neighbour equally, and `weights='distance'` weights each one by the inverse of its distance **[SKL]**. Keep this to two or three sentences.
- **A picture (step table):** the 5 nearest songs' play counts are 12, 15, 18, 20 and 85. Rows: list the values → add them (150) → divide by k = 5 → **prediction 30**. In a side column, the median would be 18. Caption: "Notice how the one heavily played song pulls the mean up. That's what KNN regression does by default, and it's why the median answer is wrong."
- **A check (numeric):** "k = 3. The three nearest songs have play counts 10, 14 and 30. What does KNN regression predict?" Answer **18**. **Catches:** 14 (the median). Feedback: (10+14+30)/3 = 18.
- **Words:** 400

### Section 3: Choosing how to measure distance (about 440 words)

- **One idea:** "nearest" depends on how you measure distance, and a different measure can pick different neighbours.
- **Plain first:** Picture two songs as points on a tempo-energy grid. You can measure the gap as the straight line between them, or as the distance walked along the grid, first across and then up. The two methods give different numbers.
- **Then the name:** **Minkowski distance**, dist(x, z) = (Σ_r |x_r − z_r|^p)^(1/p) **[Cornell]**. Explain the math in words: take the gap on each feature, raise it to p, add the results, and take the p-th root.
  - p = 1 gives **Manhattan** distance (the sum of the gaps), and p = 2 gives **Euclidean** distance (the straight line). These are standard special cases. Cornell poses them as a question and does not state the answers, so the writer should present them as standard facts and cite Cornell only for the formula. Leave out p → ∞.
  - Small worked line: gaps of 3 and 4 give Manhattan 3 + 4 = 7 and Euclidean √(9+16) = 5.
- **A picture (SVG):** a query point Q at (0, 0), song X at (3, 3) and song Y at (5, 0), in plain units. Draw the straight lines and the grid paths. A small table under it: X: Manhattan 6, Euclidean ≈ 4.24; Y: Manhattan 5, Euclidean 5. Caption: "Under Euclidean distance X is nearer; under Manhattan distance Y is nearer. Changing p changed the nearest neighbour." (derived; arithmetic shown)
- **A check (MCQ, reusing the figure's numbers in a new arrangement):** "Q = (0, 0), song A = (2, 2), song B = (3.5, 0). Which is Q's nearest neighbour under Manhattan distance?" A: 2+2 = 4, B: 3.5, so **B**. (Under Euclidean, A ≈ 2.83 is nearer.) Options: A, B, a tie, "it depends on k". **Catches:** A (using the straight-line intuition when p = 1).
- **Words:** 440

### Section 4: Why features need the same scale (about 400 words)

- **One idea:** if one feature has a much bigger range, it decides the distance almost alone.
- **Plain first:** Tempo moves in tens of beats per minute, while energy moves in tenths. A 10 BPM gap swamps a 0.6 energy gap, even though 0.6 is a huge difference in feel.
- **Then the name:** **standardization**: for each feature, subtract its mean and divide by its standard deviation, so that every feature is measured in "standard deviations from typical". Joe knows the standard deviation from statistics, so connect it to that. Cite the scikit-learn wine example, where the unscaled KNN boundary is dominated by the feature with the wider range and scaling changes the model **[SKL-scale]**.
- **A picture (step table, before and after):** new song: tempo 120, energy 0.30. Song P: 122, 0.90 (very different feel). Song R: 130, 0.32 (similar feel).
  - Unscaled Euclidean: P = √(2² + 0.6²) ≈ 2.09; R = √(10² + 0.02²) ≈ 10.0, so **P is nearest**.
  - Scaled, assuming tempo SD = 20 BPM and energy SD = 0.2 (state these as made-up values for the example): P gaps 0.1 and 3.0, ≈ 3.00; R gaps 0.5 and 0.1, ≈ 0.51, so **R is nearest**.
  - Caption: "Before scaling, tempo picks the neighbour. After scaling, both features count, and the song that actually sounds similar wins." (derived; arithmetic shown)
- **A check (MCQ):** "You add a third feature, song length in seconds (about 120 to 400). With no scaling, which feature mostly decides the distances?" Options: length, tempo, energy, "all three equally". Correct: **length**. **Catches:** "all three equally" (the belief that the metric treats features fairly on its own).
- **Words:** 400

### Section 5: How k moves you between overfitting and underfitting (about 540 words; the second-hardest section, so it is not short)

- **One idea:** small k chases noise and large k blurs everything into one answer. A good k sits between the two.
- **Plain first:** With k = 1, one mislabelled song (a lo-fi track tagged "house" by mistake) decides the genre of every new song that lands next to it. With k equal to the whole library, every new song gets whichever genre Joe owns more of, wherever it lands.
- **Then the name:** **overfitting / underfitting** (one paired term). Overfitting means the model follows the noise in the training data, and underfitting means it is too simple to follow the real pattern.
  - Classification: k = n gives the most common training label for every query **[Cornell]**. A larger k suppresses noise but makes boundaries less distinct **[SKL]**.
  - Regression: K = 1 fits are rougher than K = 9, and low K means low bias and high variance **[Stanford]**. Link bias and variance to Joe's statistics background in one sentence each. With k = n, every prediction is the mean play count of the whole library (derived from the mean rule in section 2 **[SKL]**).
- **A picture (table, then a small SVG):**
  - Table with rows k = 1 / a middle k / k = n and columns "classification (genre)", "regression (plays)", "fit". Cells: copies the single nearest song / smooth local vote or average / always the majority genre or the overall mean. Fit column: overfits / balanced / underfits.
  - SVG: plays (y) against tempo (x) for about 12 songs, with a jagged k = 1 prediction line, a smoother middle-k line, and a flat k = n line. Mark it "illustrative sketch, not real data", following the Stanford comparison. Caption: "Notice that the jagged line passes through every point (overfit) and the flat line ignores tempo entirely (underfit)."
- **A check (MCQ):** "The library has 300 house and 200 lo-fi songs. With k = 500, what genre does KNN predict for a new song that sits among lo-fi tracks?" Options: house; lo-fi; the genre of its single nearest song; a 60/40 coin flip. Correct: **house**. **Catches:** "lo-fi" (assuming that nearby songs still matter when k = n).
- Leave how to choose k (validation) to the next lesson, and say so in one line.
- **Words:** 540

### Section 6: What KNN costs in time and memory (about 600 words; the hardest section and the longest)

- **One idea:** because KNN is lazy, the cost moves from training to prediction. Every prediction compares the new song with every stored song on every feature.
- **Plain first:** Guessing one new song's genre means measuring its distance to all N songs in the library. Each of those measurements touches all D features. Twice as many songs means twice the work for every single guess.
- **Then the name:** **brute-force search**: computing the distance from the query to every training point. Its query time grows as O[DN] **[SKL]**.
- **A picture (step table, the core of the section):** one prediction, N songs, D features.

  | Step | What happens | Cost |
  |---|---|---|
  | `fit()` | store N songs × D features | almost no compute; memory holds N·D numbers (derived from "stores instances" **[SKL]**) |
  | 1. distances | one distance per stored song, each over D features | O(DN) **[SKL]** |
  | 2. pick the k nearest | scan the N distances for the k smallest | at least a pass over all N distances (derived) |
  | 3. vote or average | over k labels | O(k), small |
  | Q new songs | repeat steps 1 to 3 Q times | about Q·D·N (derived) |

  Caption: "Notice that the expensive line is a prediction line, not a training line. The model can never skip step 1, because nothing was computed in advance."
- **Technical detail after the table:**
  - Compare with Joe's linear regression: prediction is one dot product over D weights, and memory holds D + 1 numbers, whatever N is (general knowledge; keep it to one sentence).
  - Cornell's summary: as n → ∞, kNN "becomes provably very accurate, but also very slow" **[Cornell]**. That is the trade-off in one line.
  - Trees: a KD tree costs about O[D log N] per query for small D (fewer than about 20), rises to nearly O[DN] for larger D, and its overhead can make it slower than brute force. `algorithm='auto'` picks brute force when D > 15 **[SKL]**. Building a tree is a training-time cost, and it pays off over many queries **[SKL]**.
  - One sentence linking this back to the objective: the cost comes from the distance metric (D operations per pair) times lazy learning (N pairs per query, every time).
- **A check (numeric):** "The library has 10,000 songs with 2 features. Joe asks for genres for 50 new songs with brute force. How many song-to-song distances are computed in total?" Answer **500,000** (50 × 10,000). **Catches:** 10,000 (counting only one query) and 0 (believing the distances were computed during `fit()`). Feedback names both.
- **Words:** 600

### Section 7: Worked example, then your turn (about 430 words)

- **One idea:** put sections 1 to 6 together on one small library.
- **Plain first:** six songs, already standardized, one new song, k = 3: predict both its genre and its play count, and count the work.
- **Worked example (step table):** scaled songs (tempo_z, energy_z, genre, plays):
  S1 (0, 0) house 40; S2 (1, 0) house 22; S3 (0, 2) lo-fi 10; S4 (−1, −1) lo-fi 16; S5 (2, 2) house 30; S6 (3, 0) lo-fi 5.
  New song Q = (0.5, 0.5), Euclidean distances: S1 0.71, S2 0.71, S3 1.58, S4 2.12, S5 2.12, S6 2.55.
  The k = 3 nearest are S1, S2 and S3. Genre: 2 house to 1 lo-fi gives **house**. Plays: (40 + 22 + 10)/3 = **24**. Work: 6 distances × 2 features (N·D = 12 squared gaps).
- **Faded practice (same library, solution on demand):** Q = (2.5, 0.5), k = 3. The learner fills in the distances, the neighbours, the genre and the plays.
  Solution: S6 0.71, S2 1.58, S5 1.58 (then S1 2.55, S3 2.92, S4 3.81). Neighbours S6, S2 and S5 give **house** (2 to 1), and plays = (5 + 22 + 30)/3 = **19**. (All values checked by hand. The S2/S5 tie does not matter because both are inside k = 3.)
- **No separate check:** the faded task is the check.
- **Words:** 430

---

## 5. The open-ended question (one)

- **Situation:** A classmate fits a KNN classifier on 1,000,000 songs with 40 features each. `fit()` returns almost at once, but predicting genres for 10,000 new songs takes a very long time.
- **Ask:** "In two sentences, say why `fit()` was fast and why prediction is slow."
- **Model answer (revealed on click):** "`fit()` was fast because KNN is a lazy learner: it only stored the million songs and computed nothing. Each prediction has to compute the distance to all 1,000,000 stored songs across 40 features, about 40 million operations per song and roughly 10,000 times that overall, and with 40 features a KD tree won't speed this up much."
- **A good answer contains:**
  - training only stores the data (lazy learning / no model built);
  - each prediction compares against every training point (N);
  - each comparison costs work for every feature (D), so the cost per query is O(DN) and is repeated for each query;
  - optional: trees don't help much at D = 40 **[SKL]**.
- **Words:** about 150, including the model answer.

## 6. Summary and next step (about 190 words)

- **Summary (4 lines):** `fit()` only stores the data, so there is no boundary and no weights. Classification votes and regression takes the mean. Distance depends on the metric (p) and on feature scale, so standardize. Small k overfits, k = n predicts the majority label or the overall mean. Prediction costs O(DN) per query, and memory holds all N·D values.
- **Explain it in your own words:** "Explain to a classmate, in three or four sentences, why KNN is called lazy and what that laziness costs at prediction time."
- **Go further:** the primary source [Cornell]; also [SKL], [SKL-scale] and [Stanford]; community: Cross Validated (the link is not yet verified, so the writer must confirm the URL in-session or name it without a link).
- **Next lesson could cover:** choosing k with cross-validation, and the curse of dimensionality (Cornell's ℓ ≈ (k/n)^(1/d): for k = 10 and n = 1000 the neighbourhood's edge grows from 0.1 at d = 2 to 0.63 at d = 10 and 0.955 at d = 100 **[Cornell]**), which explains why "nearest" stops meaning much in high dimensions.
- **Closing:** a reminder that he can ask follow-up questions in chat, and that a short quiz on this lesson is ready.

---

## Word budget

| Part | Words |
|---|---|
| Opening and warm-up | 260 |
| 1. What `fit()` does (lazy learning) | 460 |
| 2. KNN regression (mean) | 400 |
| 3. Minkowski distance | 440 |
| 4. Standardization | 400 |
| 5. k and over/underfitting | 540 |
| 6. Time and memory cost | 600 |
| 7. Worked example and faded practice | 430 |
| Open-ended question | 150 |
| Summary, go further, closing | 190 |
| **Total** | **3,870** |

At about 150 words a minute, 3,870 words take roughly 26 minutes to read, which is within the bench's 2,700 to 6,750 band. Treat about 4,000 as a hard ceiling. The rest of the 30 minutes goes to the six checks, the faded task and the four figures and tables (pipeline map, step tables, distance SVG, k SVG).

## Revisions after focus review (these override the sections above)

1. Section 7: keep the worked example. Faded practice: Q = (2.5, 0.5) at k = 1 (S6: lo-fi, plays 5) and at k = 3 (house, plays 19), plus "which setting rests on one song and is likelier to overfit?"
2. Section 5: overfitting definition cut to one line. Add ~60 words: k = 1 has zero training error (each training point is its own nearest neighbour), so training accuracy is misleading. Add a second short MCQ check: k = n regression predicts the library's mean play count.
3. Section 3: plain-first cut to one sentence; drop the 3-4-5 line. Add ~100 words on effects: Euclidean squares gaps so one large single-feature gap counts more than under Manhattan; neighbourhood is a circle (p=2) vs diamond (p=1), changing region shapes; every Minkowski metric costs O(D) per pair, so changing p doesn't fix cost.
4. Section 2: drop the step rows; one-row contrast mean 30 vs median 18. Keep check and weights note.
5. Summary: next-lesson line is one line, no curse-of-dimensionality numbers.

## Notes for the writer

- Each section starts with a one-line plain statement and then gives the definition straight away, so the learner's "definitions first" preference is met without opening on jargon.
- Keep the MCQ options the same length and vary where the right answer sits. None of these checks may be reused as quiz items.
- Don't give away answers to quiz 0001 items beyond what the misconception fixes require. The lesson corrects the boundary and median beliefs with new examples and new numbers.
- Plain, casual wording throughout. No em dashes, no staged openers, short paragraphs.
