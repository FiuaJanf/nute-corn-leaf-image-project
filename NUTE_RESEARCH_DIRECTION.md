# NUtE Research Direction

## Recommended Main Question

建议把后续主线改成：

> 标准化玉米叶片 RGB 图像能否预测氮利用效率 NUtE？

同时保留两个辅助问题：

1. 叶片图像对 `NUtE`、`TotalN` 和 `Leaf nitrogen concentration` 的预测能力是否不同？
2. 多视角/多植株组级特征，以及 U-Net 叶片区域特征，能否增强 NUtE 预测？

## Why NUtE Should Be The Research Line

- `NUtE` 更贴近老师说的“材料是否高效利用氮”。它表示植株把已吸收氮转化为产量的能力，比单纯的总吸氮量更接近资源利用效率和育种筛选问题。
- `Leaf nitrogen concentration` 更适合包装成应用线：田间拍照后做快速氮素诊断，判断是否偏低、是否需要进一步检测或管理。
- `TotalN` 建议保留为对照线。它受整株生物量影响很大，单张或少量标准化叶片图像很难完整代表整株吸氮量。

可引用的文献方向：

- [Nitrogen Use Efficiency Definitions of Today and Tomorrow](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.637108/full)
- [Image-based NUE phenotyping in wheat](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01372/full)
- [Hyperspectral Indices for Predicting NUE in Maize Hybrids](https://www.mdpi.com/2072-4292/14/7/1721)
- [UAV multisensory maize phenotyping](https://www.mdpi.com/1424-8220/23/4/1827)

## Current Evidence From Our Data

固定使用已有无泄漏五折分组，测试集不参与模型选择。正式汇报优先使用 strict validation-selected 结果。

| Target | Setting | MAE | RMSE | R2 | Use In Report |
| --- | --- | ---: | ---: | ---: | --- |
| Leaf nitrogen concentration | R3/PL1 calibrated single-image ensemble | 0.168 | 0.221 | 0.207 | 应用诊断线 |
| TotalN | R3/PL1 single-image five-fold | 0.475 | 0.617 | 0.222 | 对照线 |
| NUtE | R3/PL1 single-image, per-fold validation-selected | 7.822 | 10.524 | 0.424 | 历史单图结果 |
| NUtE | R3/PL1 single-image, global validation-selected `tree_vote` | 7.710 | 10.379 | 0.440 | 已被 V10/PL1 替代 |
| NUtE | V10/PL1 single-image, global validation-selected `extra_trees` | 7.624 | 10.325 | 0.452 | **当前单图主结果** |
| NUtE | V10/PL1 single-image, enhanced `tree_vote` (for reference) | 7.723 | 10.396 | 0.445 | V10 tree_vote 也超过旧最优 |
| NUtE | group multi-image, no U-Net | 7.768 | 10.613 | 0.414 | 组级对照 |
| NUtE | group multi-image, with U-Net | 7.712 | 10.516 | 0.425 | U-Net 组级对照 |

关键结论：

- 在当前标准化叶片图像数据中，`NUtE` 的可预测性明显强于 `Leaf nitrogen concentration` 和 `TotalN`。
- NUtE 单图主结果已经从 R2 `0.424`（per-fold selection）逐步提升：R3/PL1 `tree_vote` R² `0.440` → **V10/PL1 `extra_trees` R² `0.452`**。V10/PL1 在增强 701 维特征下，`tree_vote` 自身 R² `0.445` 也已超过旧 R3/PL1 最优，确认 V10/PL1 是当前更强视角/植株组合。
- 优化路径一致：V10/PL1 从普通 106 维 R² `0.411` → 增强 701 维 `extra_trees` R² `0.452`，与 R3/PL1 的 `0.411` → `0.440` 提升路径平行，但 V10/PL1 最终略胜一筹。
- U-Net 对叶氮浓度连续回归没有明显增益，但对 `NUtE` 组级路径有小幅正向增益：R2 从 `0.414` 提高到 `0.425`。
- 当前 NUtE 单图主结果没有使用 U-Net；组级 + U-Net 结果说明前面的 U-Net/mask/多图聚合工作仍然有价值，只是暂时不是单图最优路径。

## View And Plant Scan

用普通 106 维特征快速筛查 `R1/R3/V5/V10 x PL1/PL2` 后，结果如下：

| Setting | MAE | RMSE | R2 |
| --- | ---: | ---: | ---: |
| V10/PL1 ordinary features | 7.797 | 10.708 | 0.411 |
| R3/PL1 ordinary features | 7.890 | 10.645 | 0.411 |
| V5/PL1 ordinary features | 7.779 | 10.773 | 0.393 |
| R1/PL1 ordinary features | 7.812 | 10.719 | 0.377 |
| V5/PL2 ordinary features | 7.979 | 11.178 | 0.347 |
| V10/PL2 ordinary features | 8.414 | 11.424 | 0.329 |
| R3/PL2 ordinary features | 8.074 | 11.369 | 0.323 |
| R1/PL2 ordinary features | 8.101 | 11.380 | 0.304 |

解释：PL1 明显比 PL2 更稳定，V10/PL1 和 R3/PL1 在普通特征下几乎并列。增强 701 维特征后，V10/PL1 的 `extra_trees` 达到 R² `0.452`，超过 R3/PL1 增强 `tree_vote` 的 R² `0.440`，因此当前推荐 V10/PL1 增强特征 `extra_trees` 作为单图主结果。

## What To Say To The Teacher

推荐表述：

> 我们一开始做的是叶片氮浓度预测，应用意义是田间快速氮素诊断。但结合老师提出的科研问题和现有实验结果，我们把主线调整为：叶片图像表型是否能预测玉米氮利用效率 NUtE。我们用同一套无泄漏五折划分比较了叶氮浓度、TotalN 和 NUtE，发现 NUtE 的 R2 最高。经过视角/植株扫描与增强特征优化，V10/PL1 增强 701 维特征配合验证集选择的 extra_trees 模型，单图 NUtE 达到 R² 0.452（RMSE 10.33），说明标准化叶片 RGB 图像中确实包含与氮利用效率有关的表型信号。

可以强调：

- 图片是 X，`NUtE` 是 Y，模型学习二者之间的非线性关系。
- 当前不是只做一个 demo，而是在比较不同氮素性状的图像可预测性。
- `Leaf nitrogen concentration` 仍然有实际应用价值，但不是最有科研故事的目标。

不要过度包装：

- 当前数据是黑色背景标准化叶片图像，不是自然田间整株图像。
- 因此现阶段应说“标准化叶片图像表型”，不要直接说已经完成“田间整株株型预测氮利用效率”。
- best-observed-test 只能作为探索线索，正式汇报数字使用 validation-selected 结果。

## Reproduce Commands

Current best V10/PL1 NUtE single-image command:

```powershell
python -B run_split_folds.py --target NUtE --splits-dir outputs/splits/leaf_nitrogen_concentration_75_15_10 --view V10 --plant 1 --feature-set all --fast --features-csv outputs/target_probe/nute_v10_pl1_enhanced_global_selection/_feature_cache/features__view_v10__plant_1__seed_42.csv --output-root outputs/target_probe/nute_v10_pl1_enhanced_global_selection
```

Previous R3/PL1 comparison (keep for reference):

```powershell
python -B run_split_folds.py --target NUtE --splits-dir outputs/splits/leaf_nitrogen_concentration_75_15_10 --view R3 --plant 1 --feature-set all --features-csv outputs/five_fold_75_15_10_leaf_nitrogen_concentration_enhanced_vote/_feature_cache/features__view_r3__plant_1__seed_42.csv --fast --output-root outputs/target_probe/nute_r3_pl1_enhanced_global_selection
python -B run_split_folds.py --target TotalN --splits-dir outputs/splits/leaf_nitrogen_concentration_75_15_10 --view R3 --plant 1 --feature-set all --features-csv outputs/five_fold_75_15_10_leaf_nitrogen_concentration_enhanced_vote/_feature_cache/features__view_r3__plant_1__seed_42.csv --fast --output-root outputs/target_probe/totaln_r3_pl1_5fold_fast
```

Group-level NUtE comparison:

```powershell
python -B optimize_group_regression_refit_nitrogen.py --target NUtE --k-values 80,160,320,600 --tree-estimators 80 --unet-features none --output-dir outputs/target_probe/group_nute_refit_enriched_no_unet
python -B optimize_group_regression_refit_nitrogen.py --target NUtE --k-values 80,160,320,600 --tree-estimators 80 --output-dir outputs/target_probe/group_nute_refit_enriched_unet_t052
```

## Next Work

1. ~~给 V10/PL1 也提取增强特征，确认它是否能超过 R3/PL1~~ —— **已完成，V10/PL1 增强 extra_trees R² 0.452 超过 R3/PL1 R² 0.440。**
2. 做 NUtE 高/中/低等级分类，便于 demo 用”潜力等级”展示，而不是直接给难解释的连续值。
3. 增加 NUtE 上传预测 demo 模式（需要先保存 NUtE 模型 bundle）。
4. 如果以后有自然田间整株图像，再把问题升级为株型、叶角、冠层结构与 NUtE 的关系。
