# B5: Few-shot cross-subject calibration for EMG
**Intern:** Mitalipova Saiida (SM)

## Question
How many calibration windows per gesture does a lightweight model need on a new subject?

## Data
NinaPro DB5, Exercise A (10 subjects, 12 gestures, 16 ch, 200 Hz). See docs/data_card.md. Raw data is not in the repo.

## How to run
1. conda env create -f environment.yml
2. Download DB5 (see data card) and open notebooks/00_explore.ipynb, then notebooks/01_baseline.ipynb (Colab works).

## Results (week 1)
Zero-shot LOSO accuracy: RF 0.283, SVM 0.261 (chance 0.083). With 10 calibration windows per gesture: up to 0.51 (RF, trained from scratch). Tables: results/baseline.csv, results/fewshot_v0.csv.

## Limitations
10 healthy subjects, 200 Hz sensors, simple features, no MCU measurements yet.

## References
Pizzolato et al., PLOS ONE, 2017. See docs/literature.md.
