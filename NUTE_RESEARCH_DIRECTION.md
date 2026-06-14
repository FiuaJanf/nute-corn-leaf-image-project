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

固定使用已有无泄漏五折分组，测试集不参与模型选择。正式汇报优先使用 strict validation-selected 结果；未见品种留出作为额外泛化压力测试，不和固定五折主结果混为同一口径。

| Target | Setting | MAE | RMSE | R2 | Use In Report |
| --- | --- | ---: | ---: | ---: | --- |
| Leaf nitrogen concentration | R3/PL1 calibrated single-image ensemble | 0.168 | 0.221 | 0.207 | 应用诊断线 |
| TotalN | R3/PL1 single-image five-fold | 0.475 | 0.617 | 0.222 | 对照线 |
| NUtE | R3/PL1 single-image, per-fold validation-selected | 7.822 | 10.524 | 0.424 | 历史单图结果 |
| NUtE | R3/PL1 single-image, global validation-selected `tree_vote` | 7.710 | 10.379 | 0.440 | 已被 V10/PL1 替代 |
| NUtE | V10/PL1 single-image, global validation-selected `extra_trees` | 7.624 | 10.325 | 0.452 | 旧 V10/PL1 基线 |
| NUtE | V10/PL1 single-image, tuned `extra_trees_1000_mf040_leaf1` | 7.670 | 10.251 | 0.460 | **当前单图主结果** |
| NUtE | V10/PL1 single-image, strict unseen-variety stress test | 7.784 | 10.537 | 0.379 | 未见品种泛化检查 |
| NUtE | V10/PL1 single-image, enhanced `tree_vote` (for reference) | 7.723 | 10.396 | 0.445 | V10 tree_vote 也超过旧最优 |
| NUtE | group multi-image, no U-Net | 7.768 | 10.613 | 0.414 | 组级对照 |
| NUtE | group multi-image, with U-Net | 7.712 | 10.516 | 0.425 | U-Net 组级对照 |

关键结论：

- 在当前标准化叶片图像数据中，`NUtE` 的可预测性明显强于 `Leaf nitrogen concentration` 和 `TotalN`。
- NUtE 单图主结果已经从 R2 `0.424`（per-fold selection）逐步提升：R3/PL1 `tree_vote` R² `0.440` → V10/PL1 baseline `extra_trees` R² `0.452` → **V10/PL1 tuned `extra_trees_1000_mf040_leaf1` R² `0.460`**。V10/PL1 在增强 701 维特征下，`tree_vote` 自身 R² `0.445` 也已超过旧 R3/PL1 最优，确认 V10/PL1 是当前更强视角/植株组合。
- 优化路径一致：V10/PL1 从普通 106 维 R² `0.411` → 增强 701 维 `extra_trees` R² `0.452` → tuned ExtraTrees R² `0.460`。最后一步是小幅模型调优，不应包装成质变。
- 严格未见品种检查已经补上：200 个品种、10 次重复、每次约 20% 品种完全留作测试，品种和 group 重叠均为 0。主模型平均 R² `0.379`、RMSE `10.537`、Pearson `0.619`、Spearman `0.615`、QWK `0.590`。这比固定五折主结果低，但仍说明模型学到的不是纯粹品种记忆。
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

解释：PL1 明显比 PL2 更稳定，V10/PL1 和 R3/PL1 在普通特征下几乎并列。增强 701 维特征后，V10/PL1 的 baseline `extra_trees` 达到 R² `0.452`，超过 R3/PL1 增强 `tree_vote` 的 R² `0.440`；进一步调参 ExtraTrees 后达到 R² `0.460`，因此当前推荐 V10/PL1 增强特征 + tuned ExtraTrees 作为单图主结果。

进一步将连续预测转为低/中/高等级后，pooled accuracy 57.90%、within-1 accuracy 93.71%、QWK 0.572。中级召回率偏低（0.352）说明三类边界模糊，更适合做"高 vs 低"两端筛查。详见上节 NUtE Level Classification。

后续 booster/feature-selection 复查中，`select100_extra_trees_700_mf040_leaf1` 的等级 QWK 可到 `0.605`，但连续回归 R² 未超过 tuned ExtraTrees 主模型；因此它适合作为“高低潜力筛查”的后续方向，不替代当前 NUtE 连续回归主结果。

## What To Say To The Teacher

推荐表述：

> 我们一开始做的是叶片氮浓度预测，应用意义是田间快速氮素诊断。但结合老师提出的科研问题和现有实验结果，我们把主线调整为：叶片图像表型是否能预测玉米氮利用效率 NUtE。我们用同一套无泄漏五折划分比较了叶氮浓度、TotalN 和 NUtE，发现 NUtE 的 R2 最高。经过视角/植株扫描、增强特征和 tuned ExtraTrees 优化，V10/PL1 增强 701 维特征的单图 NUtE 达到 R² 0.460（RMSE 10.25），说明标准化叶片 RGB 图像中确实包含与氮利用效率有关的表型信号。进一步做未见品种压力测试后，R² 约 0.379、Pearson 约 0.619，说明新材料泛化难度更高，但模型仍保留可迁移信号。

可以强调：

- 图片是 X，`NUtE` 是 Y，模型学习二者之间的非线性关系。
- 当前不是只做一个 demo，而是在比较不同氮素性状的图像可预测性。
- `Leaf nitrogen concentration` 仍然有实际应用价值，但不是最有科研故事的目标。

不要过度包装：

- 当前数据是黑色背景标准化叶片图像，不是自然田间整株图像。
- 因此现阶段应说“标准化叶片图像表型”，不要直接说已经完成“田间整株株型预测氮利用效率”。
- 未见品种结果是压力测试，不是新的最高分。它的意义是回答“是否只记住品种/材料”的追问。
- best-observed-test 只能作为探索线索，正式汇报数字使用 validation-selected 结果。

## Reproduce Commands

Current best V10/PL1 NUtE single-image command:

```powershell
python -B scripts\nute_booster_experiments.py --output-dir outputs\target_probe\nute_booster_experiments_v10_pl1_selectk --models extra_trees_1000_mf040_leaf1,select100_extra_trees_700_mf040_leaf1,select200_extra_trees_700_mf040_leaf1,select350_extra_trees_700_mf040_leaf1
```

Train the final demo bundle:

```powershell
python -B scripts\nute_booster_experiments.py --only-save-final-model --save-final-model-dir outputs\final_models\nute_v10_pl1_extra_trees_1000_mf040_leaf1 --final-model-name extra_trees_1000_mf040_leaf1 --models extra_trees_1000_mf040_leaf1
```

Strict unseen-variety stress test:

```powershell
python -B scripts\nute_unseen_variety_check.py --include-baselines --n-repeats 10
```

Output: `outputs/target_probe/nute_unseen_variety_check/NUTE_UNSEEN_VARIETY_CHECK.md`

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

1. ~~给 V10/PL1 也提取增强特征，确认它是否能超过 R3/PL1~~ —— **已完成，V10/PL1 tuned ExtraTrees R² 0.460 超过 R3/PL1 R² 0.440。**
2. ~~做 NUtE 高/中/低等级分类~~ —— **已完成。Regression-to-tertile pooled accuracy 57.90%, within-1 93.71%, QWK 0.572。详见 `outputs/target_probe/nute_level_classification/NUTE_LEVEL_CLASSIFICATION.md`。**
3. ~~增加 NUtE 上传预测 demo 模式~~ —— **已完成。`full_demo_app.py` 同时输出叶片氮浓度和 NUtE 潜力等级，NUtE final bundle 位于 `outputs/final_models/nute_v10_pl1_extra_trees_1000_mf040_leaf1/model_bundle.joblib`。**
4. ~~做初步泛化和特征解释检查~~ —— **已完成。处理间偏差稳定；特征解释显示颜色相关特征贡献最高。**
5. ~~补严格未见品种泛化检查~~ —— **已完成。V10/PL1 tuned ExtraTrees 在 10 次未见品种留出中 R² 0.379、RMSE 10.537、Pearson 0.619，泄漏重叠为 0。**
6. 如果以后有自然田间整株图像，再把问题升级为株型、叶角、冠层结构与 NUtE 的关系。

## NUtE Level Classification (Regression-to-Tertile)

基于现有 V10/PL1 增强 `extra_trees` 五折预测，每折使用训练集 NUtE tertile 阈值（33.3%/66.7%）将连续预测值映射为低/中/高三等。无数据泄漏。

### Pooled 5-Fold Results

| Metric | Value |
| --- | ---: |
| Accuracy | 57.90% |
| Balanced Accuracy | 58.06% |
| Macro-F1 | 0.5663 |
| Within-1 Accuracy | 93.71% |
| Ordinal MAE (steps) | 0.4839 |
| Quadratic Weighted Kappa | 0.5721 |
| Adjacent errors / all errors | 85.06% |
| Two-step errors | 39 / 261 |

### Per-class Recall

| Low | Medium | High |
| ---: | ---: | ---: |
| 0.5625 | 0.3518 | 0.8274 |

### Confusion Matrix (true \\ pred)

| | pred_low | pred_medium | pred_high |
| --- | ---: | ---: | ---: |
| true_low | 126 | 69 | 29 |
| true_medium | 62 | 70 | 67 |
| true_high | 10 | 24 | 163 |

### Interpretation

- 五折 pooled n=620 行，但来自 126 个不重复分组（5 折重复使用同一批组），CI 应使用有效 n=126。
- “中等”类召回率最低（0.352），大部分中等样本被分配到 low 或 high。这说明三类划分下中间类边界模糊。
- 然而 85% 错误是相邻类错误，两步错误仅 39 个（约占全部样本的 6.3%）。within-1 accuracy 93.7% 表明模型基本能区分高低两端。
- 因此更务实的应用场景是”高 NUtE vs 低 NUtE 筛查”，而不是严格三分类。
- QWK 0.572 高于之前叶氮浓度 regression-to-cut 的 QWK 0.36-0.38，说明 NUtE 的 ordinal 信号强于叶氮浓度连续值转等级。

复现命令：

```powershell
python -B analyze_nute_level_from_predictions.py
```

输出目录：`outputs/target_probe/nute_level_classification/`

## Feature Explainability

当前轻量解释性分析来自 V10/PL1 增强特征五折结果：

| Feature Group | Feature Count | Mean Rank | Interpretation |
| --- | ---: | ---: | --- |
| color | 434 | 310.3 | 当前最强，说明 NUtE 信号主要来自叶色、颜色分布和植被指数 |
| shape | 10 | 361.2 | 有一定贡献，但维度少，解释时不要夸大 |
| texture | 221 | 418.4 | 整体弱于颜色 |
| spatial | 36 | 424.9 | 整体弱于颜色 |

16 个特征在至少 3 个 fold 进入 top-20，全部属于颜色组；最稳定的是 `f_index_g_ratio_skew`，5 个 fold 都进入 top-20。汇报时可以说“模型主要利用叶色/颜色指数相关表型信号”，不要说成已经证明了因果机制。

复现命令：

```powershell
python -B analyze_nute_feature_importance.py
```
