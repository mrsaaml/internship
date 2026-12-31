# Handover note: B5, few-shot EMG calibration

**Intern:** Mitalipova Saiida (SM)  |  **Date:** 01-Jan-2027  |  **Version:** v1.0

This note is for a person who continues the project. It says how to run it again, what the limits are and what to do next.

## Where the project stands

**Question:** how many calibration windows per gesture (k) does a small model need for a new person, and does data from other people help?

**Answer so far** (NinaPro DB5, 10 people, 12 gestures, Random Forest):

- k = 1: data from other people helps, accuracy 0.371 against 0.269 (corrected p = 0.018).
- k = 5 and 10: no significant difference between the two methods. The averages are 0.438 against 0.452 and 0.480 against 0.516; the second number is the new person's own data only.
- Normalization for each person raises the accuracy without extra data (source-only: 0.288 to 0.357).
- 10 trees with depth 8 have about 63 times fewer nodes than 60 trees without a depth limit and lose 1.3 to 2.2 points.

## How to rerun

**1. Without raw data (a few minutes)**

```bash
git clone https://github.com/mrsaaml/internship.git
cd internship
conda env create -f environment.yml
conda activate b5-emg
python scripts/make_figures.py --results results --out figures
```

This draws the five final figures from the CSV files. The first part of `notebooks/03_stats.ipynb` repeats all statistical tests from the same files.

**2. From raw data (Google Colab)**

1. Download DB5 (link in `docs/data_card.md`) and put `S1_E1_A1.mat` to `S10_E1_A1.mat` in Google Drive, folder `Internship_2026/dataset`.
2. Run the notebooks in the order given in `README.md`. First set `QUICK = True` for a short test.
3. In `04_ablation.ipynb` you can run one part at a time with `RUN_A` (size), `RUN_B` (bits) and `RUN_C` (window length).
4. Colab writes the results to its own temporary `results/` folder. Download the CSV files before you close the session.

**3. Is the result correct?** Compare your numbers with the CSV files in `results/`. The baseline should be close to 0.284 (Random Forest) and 0.260 (SVM).

## What to know before you change something

- Calibration windows come only from repetitions 1 and 2, the test uses only repetitions 3 to 6. Do not mix them.
- The normalization may use only the k calibration windows. `main_1.csv` also has an older version that uses all windows of repetitions 1 and 2; it is not a fair comparison.
- `baseline.csv` is tested on all 6 repetitions, the other files on repetitions 3 to 6. Do not compare them directly.
- The number of seeds is different: 5 in `baseline.csv`, `exp2.csv` and `ablation_*.csv`, 3 in `main_1.csv` and `fewshot_v0.csv`.
- Average the seeds for each person first, then run the tests over the 10 people.

## Limits

- Only 10 healthy people from one dataset. "Not significant" does not mean "equal".
- Only Random Forest and SVM with four simple features. The small 1D-CNN from the proposal was not tested.
- Nothing was measured on a microcontroller. Fewer bits were only simulated.
- 60 trees with depth 8 looked better than the full forest, but this was found after looking at the results. It needs a new test.
- The notebooks were not run again from raw data after the Drive path was changed for v1.0.

## Open question

The gesture labels come from `restimulus`, but the repetition numbers come from `repetition`. DB5 also has `rerepetition`, which is made for `restimulus`. The effect on the results was not checked. This should be the first small check.

## Next steps

1. Check `rerepetition` (see above) and run the notebooks once from raw data.
2. Test a small 1D-CNN with the same people, windows, k and seeds.
3. Test the 60-tree, depth 8 forest again with a plan written before the run.
4. Measure memory and time on a real microcontroller.
5. Repeat the test on another dataset with more people.

## Where things are

| What | Where |
|---|---|
| Code, results, figures | this repository, release v1.0 |
| Experiment plan (frozen) | `configs/exp1.yaml` |
| Checks | `docs/checks.md` |
| Papers | `docs/literature.md` |
| Slides, poster, report section | project folder on Google Drive (ask the intern or the mentor for access) |
