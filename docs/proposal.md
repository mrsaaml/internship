# B5 Proposal: Few-shot cross-subject calibration for EMG gesture recognition

**Intern:** Mitalipova Saiida (SM)  |  **Track:** B5, TinyML gesture & biosignals  |  **Version:** v1, 11-Dec-2026

## Question
How many calibration windows per gesture (k = 1, 3, 5, 10) does a lightweight model need to reach acceptable accuracy on a new subject, compared with training from scratch on those windows and with a source-only (zero-shot) model?

## Background and gap
Models trained on other people lose a lot of accuracy on a new subject (for example 93.1% within-subject vs 69.8% across subjects in Colot et al., 2024). Few-shot methods (domain adaptation, meta-learning) reduce the calibration effort, but gains are often small and fragile (Takeuchi et al., 2026; Li et al., 2026), protocols differ between papers, and none of the core papers I read measures latency or memory on a microcontroller.

## Hypothesis
With k = 5-10 calibration windows per gesture, simple adaptation of a small model recovers a substantial part of the gap between source-only and within-subject accuracy, at a memory and compute cost that fits TinyML limits.

## Data
NinaPro DB5, Exercise A: 10 healthy subjects, 12 finger movements, 16 sEMG channels (2 Myo armbands), 200 Hz. 200 ms windows with 100 ms stride give 26,081 windows. Public dataset (Pizzolato et al., PLOS ONE, 2017). Details in `docs/data_card.md`.

## Method
- Features: MAV, RMS, WL, ZC per channel (64 per window); models: SVM and Random Forest, then a small 1D-CNN.
- Compared settings: (a) trained from scratch on k windows, (b) source-only, (c) source + k calibration windows, (d) one lightweight few-shot method from the literature (e.g. linear domain adaptation).
- Protocol: leave-one-subject-out; calibration windows come from repetitions 1-2 and test windows from repetitions 3-6 of the target subject (split before windowing, no leakage).

## Metrics
Accuracy and Macro-F1, mean and standard deviation over 5 seeds; model size (parameters), inference time and RAM estimate; Wilcoxon test across subjects for the main comparisons. MCU latency if a board is available.

## Risks
Only 10 healthy subjects and low-rate consumer sensors, so gains may be small or not significant. Four weeks are short. Board access is not confirmed, so deployment cost may be estimated (FLOPs, memory) instead of measured. Mitigation: fixed protocol, report standard deviations and tests, keep the model small.

## Timeline
- **Week 1:** literature table, data card, proposal, SVM/RF leave-one-subject-out baseline.
- **Week 2:** 1D-CNN, k sweep, scratch vs source-only vs adaptation, results table v1.
- **Week 3:** compression or window/bit-width sweep, latency and memory estimates, statistical tests.
- **Week 4:** accuracy-latency-memory tables, poster, final write-up.
