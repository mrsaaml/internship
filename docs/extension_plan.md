# Extension plan (weeks 5-8)

**Intern:** Mitalipova Saiida (SM)  |  **Date:** 01-Jan-2027  |  **Status:** proposal, to agree with the mentor

## Options

| Option | Why | Problem |
|---|---|---|
| **A. Small 1D-CNN** (my choice) | It was in the proposal but was not tested. Data, protocol and code are ready. | Few examples for a neural network; it may be worse than the forest. |
| B. Real microcontroller | Gives real memory and delay. | Needs a board, and the access is not confirmed. |
| C. More people or another dataset | Ten people are too few to see small differences. | New sensors and gestures, a lot of preparation. |

I choose A because it needs no new data or hardware. B can follow if a board is available.

## Question

Does a small 1D-CNN, trained on other people and fine-tuned on k calibration windows, reach a higher accuracy than the Random Forest with the same windows?

## What stays the same

- NinaPro DB5, Exercise A, 10 people, 12 gestures, 200 ms windows
- One person held out each time; calibration from repetitions 1-2, test on repetitions 3-6
- k = 1, 3, 5, 10 and seeds 0-4
- Accuracy and Macro-F1, paired Wilcoxon test with Holm correction

## Plan

| Week | Work | Output |
|---|---|---|
| 5 (04-08 Jan) | Check `rerepetition` against `repetition`; run the v1.0 notebooks again from raw data; write and freeze the plan of the experiment | check in `docs/checks.md`, `configs/exp2.yaml` |
| 6 (11-15 Jan) | 1D-CNN: without calibration, from scratch, and fine-tuned with k windows | notebook, CSV file |
| 7 (18-22 Jan) | Statistical tests against the forest; size of the network (parameters, memory estimate); 60-tree, depth 8 forest tested again | tables, figures |
| 8 (25-29 Jan) | Report update, slides, release v2.0; microcontroller test only if there is a board | report, release |

## Rules

- The settings of the network are chosen only with the training people, never with the test person.
- The main comparison is fixed before the run: fine-tuned CNN against source+cal forest at k = 1, 5 and 10.
- A negative result is also a result and will be reported.

## Question for the mentor

Is option A fine, and is there a microcontroller board that I can use?
