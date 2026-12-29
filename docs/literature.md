# B5: Literature table v0

**Intern:** Mitalipova Saiida (SM)  **Task:** B5, TinyML gesture & biosignals
**Topic:** Few-shot cross-subject calibration for EMG
**Version:** v0, 09-Dec-2026

## 1. Core papers (read in full)

| # | Paper | Link | Aim | Data | Method | Metric | Result | Gap / relation to B5 |
|---|---|---|---|---|---|---|---|---|
| 1 | Li, He, Zhang, 2026. Two-Stage Meta-Learning with Matched Feature Regularization for Cross-Subject sEMG Gesture Recognition Under Posture Variation. Sensors 26(17):5476 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13568297/ | Fast few-shot cross-subject adaptation, robust to arm posture | Self-collected: 11 subjects, 8 gestures, 4 postures, 8-ch armband, 500 Hz, 300 ms windows (not public) | FOMAML pre-training, then fine-tuning with matched feature regularization; 1D-CNN about 370 K params, 32.88 M FLOPs | Accuracy, Macro-F1, LOSO, Wilcoxon tests | 1 full calibration repetition: 83.26% vs 81.76% for source-pretrain + FT. 10 windows per gesture per posture: 73.52% vs 64.32% (+9.20 pp), not statistically significant (p = 0.2402) | Closest to my few-shot setting (10 windows per class). Honest about weak statistics and non-comparable protocols. Meta-training took 446.69 s vs 73.21 s. Only 11 subjects, no public data, no MCU test |
| 2 | Takeuchi and Furui, 2026. Subject-Stratified Meta-Learning for Few-Shot Adaptation in EMG-Based Gesture Recognition. EMBC, pp. 4513-4518 | https://doi.org/10.1109/EMBC60369.2026.11837316 (PDF: https://ibis.hiroshima-u.ac.jp/papers/international/takeuchi2026_embc.pdf) | Personalize to a new subject from a single calibration trial | 3 public datasets: NinaPro DB1 (10 subj, 12 gestures, 10 ch, 100 Hz), NinaPro DB5 (10 subj, 12 gestures, 16 ch, 200 Hz), Khushaba (8 subj, 14 gestures, 8 ch, 200 Hz after downsampling); 200 ms windows | SS-MAML: MAML with tasks built per subject (one trial = support set); 1D-CNN with 3 conv blocks | Accuracy, LOSO + leave-one-trial-out, 5 seeds | SS-MAML best on all 3: 63.31% (DB1), 61.61% (DB5), 91.63% (Khushaba). On DB1, fine-tuning and MAML were worse than training from scratch (negative transfer) | Good protocol to copy (LOSO, 5 seeds, single-trial calibration, public NinaPro). Gains over baselines are small (about 1-2 pp on DB1/DB5). MAML cost and model size for MCU not discussed |
| 3 | Colot et al., 2024 (arXiv 2401.05386). EMG subspace alignment and visualization for cross-subject hand gesture classification | https://arxiv.org/abs/2401.05386 | Understand and reduce the cross-subject accuracy drop | Own dataset: 14 subjects, 4 finger postures, 8 channels, 2000 Hz, 400 ms windows | 7 handcrafted time-domain features per channel (56 features), MLP baseline; KPCA common subspace + Subspace Alignment (unsupervised, no target labels) | Accuracy, LOSO | Intra-subject 93.1%, cross-subject 69.8%; with subspace alignment 79.5%. Gap not closed | Shows the size of the problem (about 23 pp drop). Cheap handcrafted features are close to my SVM/RF baseline. Only 4 simple gestures, healthy subjects |

## 2. Also skimmed (abstract only, to read later)

| # | Paper | Link | One-line relevance |
|---|---|---|---|
| 4 | Xue et al., 2023. Reduce the User Burden of Multiuser Myoelectric Interface via Few-Shot Domain Adaptation. IEEE TNSRE | https://doaj.org/article/e37a21e6ba7848c398f3836204eefc99 | Few-shot supervised domain adaptation; 97.59% and 82.78% on two HD-EMG datasets with 5 samples per gesture. Details to check in full text |
| 5 | Smedemark-Margulies et al., 2023 (arXiv 2311.14675). Fast and Expressive Gesture Recognition using a Combination-Homomorphic EMG Encoder | https://arxiv.org/abs/2311.14675 | Cuts calibration with synthetic features; small encoder (105 K params) + Random Forest. Task (combination gestures) differs from mine |

## 3. Key takeaways

1. **The problem is large.** Cross-subject accuracy drops by about 23 pp even on a simple 4-gesture task (93.1% to 69.8%), and unsupervised alignment recovers only part of it.
2. **Few-shot calibration helps, but gains are modest and fragile.** Fine-tuning and plain MAML can be worse than training from scratch (negative transfer), and a +9.20 pp gain at 10 windows per class was not statistically significant with 11 subjects.
3. **Protocols are not comparable across papers** (different datasets, gesture sets, subject splits, calibration protocols), so numbers cannot be ranked directly.
4. **Models are small** (small CNNs or handcrafted features with classical classifiers), so a TinyML path looks feasible.

## 4. Gaps for B5

- None of the three core papers measures latency, RAM or accuracy on a microcontroller.
- Few-shot calibration cost vs accuracy is rarely studied for lightweight models (SVM/RF on features, small CNN) on a fixed public benchmark.
- Statistics are weak: small subject counts, mostly self-collected data, few significance tests.
- Meta-learning is much more expensive to train (about 6x longer pre-training in paper 1) with inconsistent benefit over simple fine-tuning.

## 5. Draft research question

> How many calibration samples per gesture (k = 1, 3, 5, 10) does a lightweight model need to reach acceptable cross-subject accuracy on a public EMG dataset, and does few-shot adaptation beat training from scratch and plain pre-training + fine-tuning?

## 6. Baseline protocol idea

- LOSO evaluation, calibration with k windows/trials from the target subject, rest used for testing.
- Split by repetition before windowing (no window leakage).
- Compare: (a) from scratch on k samples, (b) pre-train on sources only, (c) pre-train + fine-tune, (d) one lightweight few-shot/UDA method.
- Features + SVM/RF first, small CNN later; 5 seeds; report accuracy and Macro-F1.
