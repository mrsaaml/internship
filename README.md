# B5: Few-shot cross-subject calibration for EMG
**Intern:** Mitalipova Saiida (SM)

## Question
How many calibration windows per gesture does a lightweight model need on a new subject?

## Data
NinaPro DB5, Exercise A (10 subjects, 12 gestures, 16 ch, 200 Hz). See docs/data_card.md. Raw data is not in the repo.

## How to run
1. conda env create -f environment.yml (or use Google Colab)
2. Download DB5 (see docs/data_card.md) and put the subject folders in Google Drive; the notebooks read them from there (path is set in the data-loading cell).
3. Run the notebooks in order (Colab works):
   - notebooks/00_explore.ipynb: data, windows, features
   - notebooks/01_baseline.ipynb: zero-shot LOSO baseline (SVM, RF) and first few-shot check
   - notebooks/02_main_1.ipynb: per-subject normalization and calibration weight sweep
   - notebooks/03_exp2.ipynb: normalization statistics from k windows only
4. Experiment plan (frozen): configs/exp1.yaml. Checks: docs/checks.md.

## Results
**Week 1.** Zero-shot LOSO accuracy: RF 0.284, SVM 0.260 (5 seeds, chance 0.083). With 10 calibration windows per gesture: up to 0.51 (RF, trained from scratch). Tables: results/baseline.csv, results/fewshot_v0.csv.

**Week 2.** Per-subject normalization raises source-only accuracy from 0.288 to 0.357 (statistics from 1 window per gesture). Source data helps only at k = 1 (0.371 vs 0.269 from scratch); at k = 10 scratch is better (0.516 vs 0.480). All results: results/results_v1.csv, figures/table1.png.

## Limitations
10 healthy subjects, 200 Hz sensors, simple features (MAV, RMS, WL, ZC), RF/SVM only, exploratory statistical tests, no MCU measurements yet.

## References
Pizzolato et al., PLOS ONE, 2017. See docs/literature.md.
