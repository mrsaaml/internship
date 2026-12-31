# B5: Few-shot cross-subject calibration for EMG

**Intern:** Mitalipova Saiida (SM), Ala-Too International University
**Version:** v1.0

## Question

How many calibration windows per gesture does a lightweight model need on a new subject, and does data from other people still help?

## Main results

Accuracy on a new person (12 gestures, chance 0.083, Random Forest, 5 seeds, features normalized per subject):

| Calibration windows per gesture | Only the new person (scratch) | Other people + calibration (source+cal) |
|---|---|---|
| 1 | 0.269 | **0.371** |
| 3 | 0.399 | 0.411 |
| 5 | 0.452 | 0.438 |
| 10 | 0.516 | 0.480 |

- Source data clearly helps at k = 1: 9.9 points in the 200 ms ablation runs, all 10 subjects, corrected p = 0.018. At k = 5 and 10 the difference between the methods is not significant.
- Per-subject normalization with 1 window per gesture raises the source-only accuracy from 0.288 (3 seeds) to 0.357.
- A forest with 10 trees of depth 8 has about 63 times fewer nodes than 60 trees without a depth limit. It loses 2.2 points at k = 1 (p = 0.006) and 1.6 and 1.3 points at k = 5 and 10 (p = 0.055).
- Rounding the features to 8, 6 or 4 bits gives no significant difference. Longer windows (400 ms) are more accurate, but the user waits longer.

Without calibration and without normalization the baseline is 0.284 for Random Forest and 0.260 for SVM (tested on all 6 repetitions).

![Accuracy against the number of calibration windows](figures/fig1_main_accuracy_vs_k.png)

## Files

| Path | What is inside |
|---|---|
| `notebooks/` | experiments, in the order given below |
| `scripts/make_figures.py` | draws figures 1 to 5 from the CSV files |
| `results/` | all results as CSV files |
| `figures/` | figures from the script and the notebooks |
| `configs/exp1.yaml` | frozen experiment plan |
| `docs/` | data card, literature table, checks, proposal, week 3 plan |

## Install

```bash
git clone https://github.com/mrsaaml/internship.git
cd internship
conda env create -f environment.yml
conda activate b5-emg
```

Without conda: Python 3.11 and `pip install -r requirements.txt`. The versions are the ones that Google Colab had when the experiments were run.

## Quick check (no raw data)

```bash
python scripts/make_figures.py --results results --out figures
```

It reads the CSV files and draws `fig1` to `fig5` again. The first part of `notebooks/03_stats.ipynb` (tests and differences between subjects) also needs only the CSV files.

## Full run (Google Colab)

The raw data is not in this repository. The notebooks that read it use Google Colab and Google Drive.

1. Download the 10 subject archives of NinaPro DB5 (link in `docs/data_card.md`) and take the files `S1_E1_A1.mat` to `S10_E1_A1.mat`.
2. Put them in Google Drive in `Internship_2026/dataset`. If your folder has another name, change `DRIVE_DIR` in the data-loading cell.
3. Run the notebooks in this order. Set `QUICK = True` in steps 2 to 5 for a fast test with one seed.

| Step | Notebook | What it does | How it gets the data |
|---|---|---|---|
| 1 | `00_explore.ipynb` | data, windows, features | asks you to upload one zip with the `.mat` files |
| 2 | `01_baseline.ipynb` | baseline (SVM, RF) and first few-shot check | asks you to upload the same zip |
| 3 | `02_main_1.ipynb` | normalization and calibration weight | Google Drive |
| 4 | `03_exp2.ipynb` | normalization from only k windows | Google Drive |
| 5 | `04_ablation.ipynb` | model size, bits, window length | Google Drive |
| 6 | `03_stats.ipynb` | paired tests and error analysis | CSV files; Google Drive only for the confusion matrix |

The full version of `04_ablation.ipynb` may take an hour or more (estimate). `00_hello.ipynb` only prints the package versions.

## Limits

- 10 healthy subjects from one dataset. A non-significant result does not prove equality.
- Only Random Forest and SVM with simple features (MAV, RMS, WL, ZC). The 1D-CNN from the proposal was not tested.
- Quantization is simulated, and nothing was measured on a microcontroller.
- One factor was changed at a time. The good result of 60 trees with depth 8 was found after looking at the data and needs confirmation.

## References

Data: Pizzolato et al. (2017), PLOS ONE, https://doi.org/10.1371/journal.pone.0186132. Other papers: `docs/literature.md`.
