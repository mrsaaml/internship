# Checks (Results v1, 17-Dec-2026)

Task B5, few-shot cross-subject calibration for EMG. Experiments: `notebooks/01_baseline.ipynb`, `notebooks/02_main_1.ipynb`, `notebooks/03_exp2.ipynb`. Frozen plan: `configs/exp1.yaml`.

## Data leakage
- [x] Calibration windows (repetitions 1-2) and test windows (repetitions 3-6) do not overlap (assert in `02_main_1` and `03_exp2`)
- [x] The held-out subject is never in the source (training) data (assert)
- [x] Normalization statistics of the target subject use only calibration windows (assert; `subject_k` variant uses only the k selected windows)
- [x] Windows are "pure": one gesture label and one repetition per window, so windows do not mix repetitions
- [x] Metrics are computed on test windows only

## Units and consistency
- [x] Accuracy and Macro-F1 are fractions in [0, 1] in all CSV files (assert in the Results v1 cell)
- [x] Gesture labels are 1-12 in all experiments; the rest label (0) is dropped
- [x] `baseline.csv` is tested on all repetitions; `main_1.csv` and `exp2.csv` on repetitions 3-6, so compare `source_only` inside `main_1.csv`, not with `baseline.csv`
- [x] Seeds: baseline 5, main_1 3, exp2 5

## Reproducibility
- [x] The baseline was re-run from the frozen config and gave the same numbers (RF 0.284 vs 0.283, SVM 0.260 vs 0.261)
- [x] Results v1 is assembled from `baseline.csv`, `main_1.csv` and `exp2.csv` in standard columns (task, model, metric, value, seed, subject, k, weight, norm)

## Known limits
- 10 healthy subjects, Random Forest and SVM only, fixed calibration weight 20
- Statistical tests are exploratory: no correction for multiple comparisons
