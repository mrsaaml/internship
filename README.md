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
   - notebooks/04_ablation.ipynb: model size, feature bit-width and window length (5 seeds)
   - notebooks/03_stats.ipynb: paired tests with Holm correction and error analysis (needs only the CSV files in results/)
4. Final figures: `python scripts/make_figures.py` (reads results/, writes figures/fig1 to fig5).
5. Experiment plan (frozen): configs/exp1.yaml. Week 3 plan: docs/plan_w3.md. Checks: docs/checks.md.

## Results
**Week 1.** Zero-shot LOSO accuracy: RF 0.284, SVM 0.260 (5 seeds, chance 0.083). With 10 calibration windows per gesture: up to 0.51 (RF, trained from scratch). Tables: results/baseline.csv, results/fewshot_v0.csv (3 seeds).

**Week 2.** Per-subject normalization raises source-only accuracy from 0.288 to 0.357 (statistics from 1 window per gesture). Source data helps only at k = 1 (0.371 vs 0.269 from scratch); at k = 10 scratch is better (0.516 vs 0.480). All results: results/results_v1.csv, figures/table1.png (experiment 1, results/main_1.csv, uses 3 seeds; the other files use 5).

**Week 3.** Ablation (RF, 5 seeds): a 10-tree forest of depth 8 loses 1.6 and 1.3 pp at k = 5 and 10 (not significant after Holm correction, p = 0.055) with about 61 times fewer tree nodes; 8, 6 and 4-bit features are not significantly different from float; longer windows (400 ms) are more accurate; source+cal is better than scratch at k = 1 for 100 and 200 ms windows. A 60-tree forest of depth 8 was more accurate than the baseline (found after looking at the results, needs confirmation). Files: results/ablation_*.csv, results/stats_*.csv, figures/.

## Limitations
10 healthy subjects, 200 Hz sensors, simple features (MAV, RMS, WL, ZC), RF/SVM only, one factor varied at a time, quantization simulated, CPU time measured on Google Colab (no microcontroller measurements yet). Non-significant results do not prove equality.

## References
Pizzolato et al., PLOS ONE, 2017. See docs/literature.md.
