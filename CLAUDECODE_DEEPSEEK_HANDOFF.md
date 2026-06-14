# Claude Code + DeepSeek Project Handoff

This file is the compact handoff for continuing the project with Claude Code using DeepSeek or another mostly text-first model. Read this first before exploring the repository.

## Message To Paste Into Claude Code

```text
请先打开并阅读 D:\111课程实验\CLAUDECODE_DEEPSEEK_HANDOFF.md，然后按里面的优先级继续项目。

要求：
1. 质量优先，不要为了省 API 牺牲结果；但不要重复跑已经有明确结论的实验。
2. 当前主线是 NUtE，不是继续刷叶片氮浓度或氮等级分类。
3. 先确认当前结果和工作区状态，再跑下一步最有价值的实验。
4. 所有新结论要写回项目文档和 demo 工作台，最后做语法/页面验证并提交 git。
5. 不要夸大：当前图片是黑色背景标准化玉米叶片图，不是自然田间整株图像。
```

## Current Project Goal

The project predicts maize nitrogen traits from standardized black-background leaf RGB images.

Teacher-facing research question:

> 标准化玉米叶片 RGB 图像能否预测玉米氮利用效率 NUtE？

Recommended narrative:

- `NUtE`: main scientific/research line. It asks whether image phenotype reflects nitrogen-use efficiency.
- `Leaf nitrogen concentration`: application/demo line for field nitrogen diagnosis.
- `TotalN`: comparison line, not the core selling point, because total N is strongly affected by whole-plant biomass.

## Current Repository State

Project root:

```text
D:\111课程实验
```

Latest important commits before this handoff:

```text
6a1e6b7 feat: improve nute model selection
5d055af feat: add nute research target workflow
9b9f807 feat: show per-image processing previews
```

The worktree was clean before this handoff file was created.

Key files to read first:

```text
NUTE_RESEARCH_DIRECTION.md
CURRENT_BEST_RESULTS.md
RUN_COMMANDS.md
README.md
PROJECT_HISTORY_AND_DECISIONS.md
full_demo_app.py
corn_nitrogen_ai/run_split_folds.py
optimize_group_regression_refit_nitrogen.py
```

Important data:

```text
表型数据最终版.xlsx
image/
outputs/splits/leaf_nitrogen_concentration_75_15_10/
```

Important labels in the phenotype workbook:

```text
Leaf nitrogen concentration
TotalN
NUtE
Leaf biomass / Stem biomass / Grain biomass / Total plant biomass
Leaf nitrogen content / Stem nitrogen content / Grain nitrogen content
```

Main grouping key:

```text
group_plot_rep_n = plot_id + rep + nitrogen
```

Views/plants:

```text
R1, R3, V5, V10
PL1, PL2
```

## Current Results

Use these as the baseline. Do not rerun them unless code changes require verification.

| Target | Setting | MAE | RMSE | R2 | Notes |
| --- | --- | ---: | ---: | ---: | --- |
| Leaf nitrogen concentration | R3/PL1 calibrated single-image ensemble | 0.168 | 0.221 | 0.207 | Current upload demo target |
| TotalN | R3/PL1 single-image five-fold | 0.475 | 0.617 | 0.222 | Comparison only |
| NUtE | R3/PL1 single-image, per-fold validation-selected | 7.822 | 10.524 | 0.424 | Previous NUtE single-image result |
| NUtE | V10/PL1 single-image, global validation-selected `extra_trees` | 7.624 | 10.325 | 0.452 | **Current best NUtE single-image result (2026-06-14 update)** |
| NUtE | V10/PL1 single-image, enhanced `tree_vote` (reference) | 7.723 | 10.396 | 0.445 | V10/PL1 tree_vote also beats old R3 best |
| NUtE | R3/PL1 single-image, global validation-selected `tree_vote` | 7.710 | 10.379 | 0.440 | Previous best, now replaced |
| NUtE | group multi-image, no U-Net | 7.768 | 10.613 | 0.414 | Group-level comparison |
| NUtE | group multi-image, with U-Net | 7.712 | 10.516 | 0.425 | U-Net group route |

Current best NUtE single-image result file:

```text
outputs/target_probe/nute_v10_pl1_enhanced_global_selection/view_v10__plant_1__feature_all/global_validation_selection.json
```

The selected model is:

```text
extra_trees
```

Feature count: 701 enhanced features (confirmed in each fold's run_summary.json).

Important point about U-Net:

- The current best **single-image NUtE** result does **not** use U-Net.
- U-Net is used in the **group multi-image NUtE** route through cached U-Net features.
- U-Net is still useful to report because it improves group-level NUtE from R2 `0.414` to `0.425`, but do not claim it is the current single-image winner.

## V10/PL1 Enhanced Run Notes

The V10/PL1 enhanced feature cache must be generated before the fold run (it does not exist in the previous `_feature_cache`). Use:

```powershell
python -B extract_v10_features.py --view V10 --plant 1 --output-dir outputs/target_probe/nute_v10_pl1_enhanced_global_selection
```

This extracts 701 feature columns for 1245 V10/PL1 images (takes ~4-5 min for 1245 images). Then run the 5-fold:

## Already Tested, Do Not Waste Time Repeating

1. NUtE calibration on R3/PL1 enhanced features:

```text
outputs/target_probe/nute_r3_pl1_enhanced_global_calibration/
```

Global validation-selected calibrated model:

```text
tree_vote_calibrated, RMSE 10.434, R2 0.434
```

This is worse than uncalibrated `tree_vote` R2 `0.440`, so do not use calibration as the main result unless new features change the situation.

2. Ordinary 106-feature view scan:

```text
outputs/target_probe/nute_view_scan_regular_features/view_scan_summary.csv
```

Top rows:

```text
V10/PL1 ordinary features: R2 0.411, RMSE 10.708
R3/PL1 ordinary features:  R2 0.411, RMSE 10.645
V5/PL1 ordinary features:  R2 0.393, RMSE 10.773
R1/PL1 ordinary features:  R2 0.377, RMSE 10.719
```

Interpretation:

- PL1 is clearly better than PL2.
- V10/PL1 and R3/PL1 are both promising under ordinary features.
- R3/PL1 enhanced features currently win with R2 `0.440`.

3. Nitrogen level classification has already been heavily optimized. It is no longer the main research line. Do not spend the next phase trying to squeeze another tiny classification gain unless the user explicitly asks.

## Next Best Work, Quality Priority

### Priority 1: Test Enhanced V10/PL1 For NUtE

Reason:

- Ordinary V10/PL1 is essentially tied with ordinary R3/PL1.
- R3/PL1 improved from ordinary R2 about `0.411` to enhanced R2 `0.440`.
- Therefore V10/PL1 enhanced features are the most plausible next improvement.

Run:

```powershell
python -B run_split_folds.py `
  --target NUtE `
  --splits-dir outputs/splits/leaf_nitrogen_concentration_75_15_10 `
  --view V10 `
  --plant 1 `
  --feature-set all `
  --fast `
  --force-features `
  --output-root outputs/target_probe/nute_v10_pl1_enhanced_global_selection
```

After running, inspect:

```text
outputs/target_probe/nute_v10_pl1_enhanced_global_selection/view_v10__plant_1__feature_all/five_fold_model_summary.csv
outputs/target_probe/nute_v10_pl1_enhanced_global_selection/view_v10__plant_1__feature_all/global_validation_selection.json
```

Important check:

- Open one fold `run_summary.json`.
- Confirm `features` is around `396`, not `106`.
- If it is `106`, the enhanced feature extraction path did not fire; inspect `corn_nitrogen_ai/features.py` and the cache path logic before interpreting the result.

Decision rule:

- If V10/PL1 enhanced R2 > `0.440`, update the project to make it the NUtE single-image main result.
- If not, keep R3/PL1 enhanced `tree_vote` as the main result and report V10/PL1 as a close but not better alternative.

### Priority 2: Add A Real NUtE Demo Mode Only If There Is A Saved Model Bundle

Current `full_demo_app.py` upload prediction still uses the leaf nitrogen concentration model. It only **shows NUtE research results**, it does not yet predict NUtE for uploaded images.

Quality route:

1. Inspect `train_final_model.py` and `predict_image.py`.
2. Train/save a final NUtE single-image bundle for the selected view/plant/model if the code supports `--target NUtE` and `tree_vote`.
3. Add an explicit demo mode:

```text
叶片氮浓度预测（应用诊断）
NUtE 潜力预测（科研原型）
```

4. For NUtE, consider showing high/medium/low potential rather than overclaiming precise continuous values.

Do not simply relabel the current leaf-nitrogen demo output as NUtE. That would be wrong.

### Priority 3: NUtE High/Medium/Low Classification

Reason:

- The continuous RMSE is about `10.4`, so exact NUtE values are not precise enough for fine ranking.
- A tertile or ordinal high/medium/low result may be more useful for teacher-facing demo and breeding-screening language.

Suggested approach:

- Use train-fold tertile cutoffs to avoid test leakage.
- Report accuracy, macro-F1, within-1 accuracy, and quadratic weighted kappa if possible.
- Compare against regression-to-tertile from the current `tree_vote` predictions before building a new classifier.

Do this after Priority 1 unless the user asks for demo usability first.

### Priority 4: Generalization Check

Teacher may ask whether the model memorizes varieties or treatments.

Useful checks:

- Unseen-variety split for NUtE.
- Treatment-wise error for NUtE.
- Residual plot or error by nitrogen treatment.

Do not overcomplicate this unless preparing final report/PPT.

### Priority 5: Explainability

For scientific reporting, add a concise interpretation of what image features matter.

Low-cost options:

- Feature group ablation for NUtE: color, vegetation, texture, shape.
- Tree-based feature importance from `extra_trees` or `random_forest`.
- Permutation importance on the validation split.

Avoid heavy SHAP unless necessary.

## Commands You May Need

Current best R3/PL1 NUtE single-image command:

```powershell
python -B run_split_folds.py `
  --target NUtE `
  --splits-dir outputs/splits/leaf_nitrogen_concentration_75_15_10 `
  --view R3 `
  --plant 1 `
  --feature-set all `
  --features-csv outputs/five_fold_75_15_10_leaf_nitrogen_concentration_enhanced_vote/_feature_cache/features__view_r3__plant_1__seed_42.csv `
  --fast `
  --output-root outputs/target_probe/nute_r3_pl1_enhanced_global_selection
```

Group-level NUtE no U-Net:

```powershell
python -B optimize_group_regression_refit_nitrogen.py `
  --target NUtE `
  --k-values 80,160,320,600 `
  --tree-estimators 80 `
  --unet-features none `
  --output-dir outputs/target_probe/group_nute_refit_enriched_no_unet
```

Group-level NUtE with U-Net:

```powershell
python -B optimize_group_regression_refit_nitrogen.py `
  --target NUtE `
  --k-values 80,160,320,600 `
  --tree-estimators 80 `
  --output-dir outputs/target_probe/group_nute_refit_enriched_unet_t052
```

Start full project workbench:

```powershell
python -B full_demo_app.py --host 127.0.0.1 --port 8770 --open-browser
```

Syntax check after edits:

```powershell
python -m py_compile full_demo_app.py corn_nitrogen_ai/run_split_folds.py optimize_group_regression_refit_nitrogen.py
```

## Demo Current State

`full_demo_app.py` currently has:

- Multi-image upload.
- Scope choice:
  - 同一植株多视角
  - 同一区域多株
- Per-image previews and results.
- NUtE research result cards/tables.
- View/plant scan table.
- U-Net clarification.

It does not yet have a true uploaded-image NUtE prediction mode. Add that only after saving a proper NUtE model bundle.

## Reporting Language

Good teacher-facing statement:

```text
我们不是只做一个会跑的 demo，而是在比较不同氮素性状与叶片图像表型之间的关系。
叶片氮浓度适合做应用诊断，TotalN 受整株生物量影响较大，当前数据中 NUtE 的图像可预测性最高。
R3/PL1 单图增强特征结合全局验证选择的 tree_vote 可达到 R2 0.440，说明叶片 RGB 图像中确实包含与氮利用效率有关的表型信号。
但当前数据是标准化黑色背景叶片图，不是自然田间整株图像，所以结论应限定为“标准化叶片图像表型能反映 NUtE 的一部分变异”。
```

Important caveats:

- R2 `0.440` is meaningful but not laboratory-grade quantification.
- RMSE about `10.4` NUtE units means use it for screening/trend/potential, not exact value ranking.
- Do not claim whole-plant field architecture unless new field images are available.
- Do not use `best_observed_test` as the formal number.

## Git Expectations

Before edits:

```powershell
git status --short
```

After edits:

```powershell
python -m py_compile <changed python files>
git diff --check
git add <changed files>
git commit -m "..."
```

Keep outputs under `outputs/`; they are generally ignored by git. Commit code and documentation, not large generated outputs unless the repo already tracks a specific small summary file.

## Text-Only / DeepSeek Notes

DeepSeek may not reliably inspect screenshots or visual layout. Use text outputs:

- Read HTML text from `full_demo_app.py` or use browser DOM text if available.
- Use CSV/JSON summaries instead of screenshots for numeric claims.
- If doing PPT or visual report later, require a render/visual QA pass before final delivery.

End goal for the next phase:

1. Confirm whether enhanced V10/PL1 beats R3/PL1 for NUtE.
2. Keep or update the NUtE main result accordingly.
3. If time allows, create a real NUtE potential demo mode using a saved NUtE model bundle.
4. Update `NUTE_RESEARCH_DIRECTION.md`, `CURRENT_BEST_RESULTS.md`, `RUN_COMMANDS.md`, and `full_demo_app.py`.
5. Verify and commit.
