# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-08 05:51 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.85 (0.80-0.88) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 (0.33-0.67) |
| `c1-skills` | 1 | 0.83 | 0 | 0.67 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 0.55 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 1.00 | 0 | 0.67 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 1.00 | 0 | 0.74 (0.74-0.75) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 (0.17-0.50) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 788.5k (736.4k-820.5k) | 47.3k (43.1k-49.5k) | 3.9 (3.7-4.2) | 2.3 (1-4) | 0.79 (0.75-0.82) |
| `c1-skills` | 1 | 718.6k | 43.3k | 3.8 | 2 | 0.75 |
| `c2-review` | 1 | 1.22M | 41.1k | 3.4 | 2 | 0.95 |
| `c3-split` | 1 | 2.28M | 73.4k | 7.0 | 6 | 1.51 |
| `final` | 2 | 2.24M (2.11M-2.37M) | 81.0k | 8.4 (8.3-8.4) | 5 (4-6) | 1.58 (1.53-1.62) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 285.5k (212.7k-328.4k) | 11.6k (10.9k-12.5k) | 1.3 (1.2-1.4) | 1 | 0.27 (0.25-0.29) |
| `c1-skills` | 1 | 203.2k | 9.2k | 1.1 | 1 | 0.23 |
| `c2-review` | 1 | 407.4k | 16.1k | 2.0 | 1 | 0.37 |
| `c3-split` | 1 | 396.7k | 14.9k | 1.8 | 1 | 0.36 |
| `final` | 2 | 502.9k (439.6k-566.2k) | 19.0k (16.3k-21.6k) | 2.1 (1.9-2.4) | 1.5 (1-2) | 0.40 (0.38-0.42) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 345.3k (324.4k-384.0k) | 10.2k (9.5k-10.8k) | 1.2 (1.1-1.3) | 0 | 0.39 (0.38-0.40) |
| `c1-skills` | 1 | 828.1k | 25.0k | 2.2 | 2 | 0.54 |
| `c2-review` | 1 | 965.3k | 25.3k | 2.5 | 2 | 0.77 |
| `c3-split` | 1 | 1.11M | 27.5k | 2.6 | 2 | 0.77 |
| `final` | 2 | 831.6k (812.2k-850.9k) | 21.2k (20.4k-22.0k) | 2.2 (2.1-2.2) | 2 | 0.75 (0.74-0.76) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.22M (1.03M-1.31M) | 25.0k (22.7k-26.8k) | 2.7 (2.5-2.9) | 1.3 (0-2) | 1.03 (1.00-1.05) |
| `c1-skills` | 1 | 708.5k | 11.3k | 1.7 | 0 | 0.72 |
| `c2-review` | 1 | 548.9k | 9.8k | 1.5 | 0 | 0.67 |
| `c3-split` | 1 | 529.2k | 9.9k | 1.4 | 0 | 0.68 |
| `final` | 2 | 804.0k (768.1k-839.9k) | 14.4k (14.4k-14.5k) | 1.9 (1.9-2.0) | 0 | 0.75 (0.73-0.77) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 2.64M (2.51M-2.72M) | 94.1k (90.4k-96.8k) | 9.2 (8.9-9.5) | 4.7 (4-5) | 2.47 (2.44-2.51) |
| `c1-skills` | 1 | 2.46M | 88.8k | 8.8 | 5 | 2.24 |
| `c2-review` | 1 | 3.14M | 92.3k | 9.3 | 5 | 2.76 |
| `c3-split` | 1 | 4.31M | 125.7k | 12.8 | 9 | 3.32 |
| `final` | 2 | 4.37M (4.20M-4.55M) | 135.6k (132.2k-139.0k) | 14.6 (14.3-14.8) | 8.5 (7-10) | 3.48 (3.42-3.54) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 3 | 4 | 4 | 5 |
| Lesson | Alignment with the learning goal | 4 | 4 | 5 | 5 |
| Lesson | Overall quality | 4 | 4 | 4 | 5 |
| Quiz | Difficulty | 2 | 3 | - | 2 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 4 |
| Quiz | Wording and possible misreadings | 2 | 3 | - | 4 |
| Quiz | Writing quality | 5 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 4 | - | 5 |
| Feedback | Explains enough | 3 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 3 | 3 | - | 4 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 4 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 502.9k (439.6k-566.2k) | 19.0k (16.3k-21.6k) | 2.1 (1.9-2.4) | 1.5 (1-2) | 0.40 (0.38-0.42) |
| `final-minus-reviewer` | 1 | 211.7k | 8.2k | 1.1 | 0 | 0.22 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on knn

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.75 | 0 | 0.81 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |
| `final` | 2 | 0.75 | 0 | 0.74 (0.69-0.79) | 0 | 1.00 | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.38 (0.25-0.50) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 994.5k | 41.1k | 4.0 | 1 | 0.76 |
| `final` | 2 | 2.38M (2.23M-2.53M) | 87.5k (85.2k-89.9k) | 15.5 (8.6-22.4) | 5 | 1.62 (1.59-1.64) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 306.2k | 7.4k | 0.9 | 0 | 0.22 |
| `final` | 2 | 349.3k (328.1k-370.6k) | 16.4k (15.8k-17.0k) | 1.9 | 1 | 0.37 (0.36-0.37) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 153.7k | 3.8k | 0.4 | 0 | 0.16 |
| `final` | 2 | 289.6k (286.9k-292.3k) | 7.7k (7.5k-7.8k) | 0.9 | 1 | 0.24 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 677.2k | 10.9k | 1.4 | 0 | 0.55 |
| `final` | 2 | 474.5k (455.2k-493.7k) | 9.2k (8.6k-9.7k) | 1.2 | 0 | 0.47 (0.44-0.50) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.13M | 63.1k | 6.7 | 1 | 1.70 |
| `final` | 2 | 3.49M (3.34M-3.65M) | 120.8k (119.7k-121.8k) | 19.5 (12.7-26.3) | 7 | 2.69 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
