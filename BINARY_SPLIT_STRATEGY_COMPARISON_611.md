# NUtE / TotalN Binary Split Strategy Comparison

This note compares two binary-classification strategies on the corrected 6.11 labels:

1. **Median split**: keep all samples and split high/low by the training-set median.
2. **Drop-middle split**: remove ambiguous middle samples and classify only clear low vs clear high.

All thresholds are computed from each fold's training set only, then applied to validation/test.

## Why Both Are Useful

| Strategy | What It Answers | Strength | Weakness | Best Use |
| --- | --- | --- | --- | --- |
| Median split | Can we classify every sample as high or low? | Uses all samples; most honest for deployment | Harder because boundary samples are noisy | Formal scientific baseline |
| Drop middle 1/3 | Can we distinguish low-third from high-third? | Better matches obvious high/low screening | Ignores middle 1/3, so task is easier | Practical screening comparison |
| Drop middle 1/2 | Can we distinguish the most extreme low/high quartiles? | Highest accuracy and AUC | Uses only about half the usable test samples | Explains how 0.8 can appear |

## Corrected NUtE Results

V10/PL1 single-image enhanced features, fixed group split:

| Split Strategy | Label Rule | Test Samples/Fold | Accuracy | Balanced Accuracy | Macro-F1 | AUC |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Median split | all samples, train median threshold | 124.0 | 0.681 | 0.686 | 0.679 | 0.733 |
| Drop middle 1/3 | bottom 1/3 vs top 1/3 | 79.8 | 0.734 | 0.740 | 0.732 | 0.769 |
| Drop middle 1/2 | bottom 25% vs top 25% | 57.0 | 0.748 | 0.751 | 0.747 | 0.809 |

Takeaway:

- Dropping middle samples improves NUtE accuracy by about `+5.4` to `+6.7` percentage points.
- The clearest high/low quartile task reaches AUC `0.809`, so the model has useful ranking signal at the extremes.
- Accuracy still does not stably reach `0.8` on the fixed group split.

## Corrected TotalN Results

V10/PL1 single-image enhanced features, fixed group split:

| Split Strategy | Label Rule | Test Samples/Fold | Accuracy | Balanced Accuracy | Macro-F1 | AUC |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Median split | all samples, train median threshold | 124.0 | 0.685 | 0.686 | 0.678 | 0.771 |
| Drop middle 1/3 | bottom 1/3 vs top 1/3 | 86.4 | 0.727 | 0.712 | 0.711 | 0.796 |
| Drop middle 1/2 | bottom 25% vs top 25% | 65.4 | 0.713 | 0.711 | 0.703 | 0.782 |

Takeaway:

- TotalN is similar to NUtE for high/low classification.
- TotalN has slightly better all-sample median-split AUC, but NUtE has the best extreme-quartile accuracy/AUC.

## Group-Level Multi-Image Check

Corrected NUtE, group-level multi-view/multi-plant features with U-Net:

| Split Strategy | Label Rule | Test Samples/Fold | Accuracy | Balanced Accuracy | Macro-F1 | AUC |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Median split | all groups, train median threshold | 126.0 | 0.662 | 0.667 | 0.660 | 0.705 |
| Drop middle 1/3 | bottom 1/3 vs top 1/3 | 80.8 | 0.713 | 0.722 | 0.711 | 0.773 |
| Drop middle 1/2 | bottom 25% vs top 25% | 57.2 | 0.724 | 0.729 | 0.723 | 0.795 |

The current group-level route does not beat the V10/PL1 single-image route for binary NUtE classification.

## Random Split Diagnostic

NUtE V10/PL1 single-image, 50 random splits:

| Split Strategy | Mean Accuracy | Max Accuracy | Min Accuracy |
| --- | ---: | ---: | ---: |
| Median split | 0.664 | 0.776 | 0.592 |
| Drop middle 1/3 | 0.708 | 0.780 | 0.598 |
| Drop middle 1/2 | 0.730 | 0.817 | 0.613 |

This explains the possible `0.8` result:

> On the easiest setting, bottom 25% vs top 25%, a favorable random split can reach `0.817`. But the average is `0.730`, and the fixed group split result is `0.748`.

## Recommended Reporting

Use both strategies, but label them differently:

| Report Role | Recommended Number | Suggested Wording |
| --- | --- | --- |
| Formal baseline | NUtE median split accuracy `0.681` | "When every sample is forced into high/low, accuracy is about 68%." |
| Practical screening | NUtE low/high quartile accuracy `0.748`, AUC `0.809` | "For clearly low vs clearly high NUtE materials, accuracy rises to about 75%, with AUC above 0.80." |
| Comparison with 0.8 claim | random split max `0.817` | "A 0.8 result is possible under favorable random split and extreme-only labels, but not yet stable under the fixed group split." |

Do not report simply "NUtE binary accuracy = 0.8" unless the split strategy, sample filtering, and validation method are stated.
