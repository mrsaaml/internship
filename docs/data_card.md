# Data card: NinaPro DB5 (Exercise A)

**Task:** B5, TinyML gesture & biosignals  **Intern:** Mitalipova Saiida (SM)
**Date:** 10-Dec-2026  **Notebook:** `notebooks/00_explore.ipynb`

## Source and licence
- **Source:** NinaPro project, Database 5 (DB5). Data page: https://ninapro.hevs.ch/instructions/DB5.html
- **Reference to cite:** Pizzolato S., Tagliapietra L., Cognolato M., Reggiani M., Müller H., Atzori M. (2017). Comparison of six electromyography acquisition setups on hand movement classification tasks. PLOS ONE 12(10): e0186132. https://doi.org/10.1371/journal.pone.0186132
- **Licence / terms of use:** no explicit licence is stated on the DB5 page (checked 10-Dec-2026). The page only asks users to refer to the paper above for detailed guidelines and to cite it when the dataset is used. The data is publicly and freely downloadable.
- **Access:** direct download of one zip per subject (s1.zip ... s10.zip) from the DB5 page.

## Content
- **Subjects:** 10 intact (healthy) subjects, all right-handed (8 male, 2 female; ages 22-34, per the DB5 table).
- **Sensors:** 2 Thalmic Myo armbands, 16 sEMG channels in total, sampled at **200 Hz**.
- **Protocol (whole DB5):** 6 repetitions of 52 movements plus rest; each repetition about 5 s followed by 3 s of rest. Three exercises (A, B, C).
- **Used here:** Exercise A only, **12 basic finger movements** (+ rest, label 0). Files `S1_E1_A1.mat` ... `S10_E1_A1.mat`.
- **Variables used from `.mat` files:** `emg` (samples x 16), `restimulus` (gesture label, 0 = rest), `repetition` (repetition id), `frequency`.

## Size
- **Files used:** 10 (Exercise A, one per subject), **38.42 MB** in total.
- **Recording length:** 130,267 - 151,793 samples per subject (about 10.9 - 12.6 min).

## Windowing
- 200 ms windows (40 samples), 100 ms stride (50% overlap).
- Only pure windows are kept (single gesture label and single repetition inside the window); rest windows are dropped.
- **Result:** 26,081 windows in total, 2,252 - 2,981 per subject, 139 - 361 windows per gesture per subject (classes are slightly unbalanced).
- Each window keeps its repetition id (1-6), so train/test can be split by repetition.
- Features computed in the notebook: MAV, RMS, WL, ZC per channel (64 features per window).

## Planned splits
- Leave-one-subject-out (LOSO).
- Calibration = k windows per gesture from the target subject (k = 1, 3, 5, 10), selected by repetition; the rest of the target subject is the test set.
- Split by repetition **before** windowing to avoid leakage between calibration and test windows.
- 5 seeds, mean and standard deviation reported.

## Known limitations
- Only 10 healthy subjects.
- Low sampling rate (200 Hz) and consumer-grade Myo armbands, noisier than clinical EMG.
- Exercise A contains simple finger movements only; results may not transfer to grasps (Exercises B, C).
- Class counts per subject vary from 139 to 361 windows per gesture.

## Privacy
- Public, anonymised dataset, no personal data in the repo. Raw data is NOT committed (`data/` is in `.gitignore`).

## How to reproduce
1. Download `s1.zip` ... `s10.zip` from the DB5 page and unzip.
2. Put the folders into one `dataset.zip` (or upload `S*_E1_A1.mat` files).
3. Run `notebooks/00_explore.ipynb` in Colab and upload the zip when asked.
