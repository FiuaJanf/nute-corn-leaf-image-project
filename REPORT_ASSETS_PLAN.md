# Report Assets Plan

用途：给后续课程汇报、PPT 和老师问答准备图表素材。原则是先回答科研问题，再展示 demo；不要把标准化叶片图像结果夸大成自然田间整株模型。

## 1. 核心故事页

标题建议：

> 标准化玉米叶片 RGB 图像能否预测氮利用效率 NUtE？

一页逻辑：

```text
老师的问题：图像/株型能否反映氮吸收和氮利用效率
我们的数据：黑色背景标准化玉米叶片图像 + 表型 Excel
我们的比较：Leaf nitrogen concentration / TotalN / NUtE
当前结论：NUtE 的图像可预测性最好，且未见品种压力测试仍有正信号
边界：不是自然田间整株模型，不替代实验室测定
```

## 2. 必备结果表

表名：三个氮素目标的可预测性比较

来源：
- `CURRENT_BEST_RESULTS.md`
- `NUTE_RESEARCH_DIRECTION.md`
- `outputs/target_probe/nute_unseen_variety_check/metrics_summary.json`

建议列：

| Target | 数据/设置 | MAE | RMSE | R2 | 汇报角色 |
|---|---|---:|---:|---:|---|
| Leaf nitrogen concentration | R3/PL1 calibrated single-image ensemble | 0.168 | 0.221 | 0.207 | 应用诊断线 |
| TotalN | R3/PL1 single-image five-fold | 0.475 | 0.617 | 0.222 | 对照线 |
| NUtE | V10/PL1 tuned ExtraTrees | 7.670 | 10.251 | 0.460 | 科研主线 |
| NUtE | V10/PL1 unseen-variety stress test | 7.784 | 10.537 | 0.379 | 泛化压力测试 |

## 3. 算法优化路径图

图名：NUtE 单图模型优化路径

建议做成横向箭头或柱状图：

```text
V10/PL1 ordinary 106 features
R2 0.411
        ↓
V10/PL1 enhanced 701 features + ExtraTrees
R2 0.452
        ↓
V10/PL1 tuned ExtraTrees
R2 0.460
```

讲法：这是小幅稳定优化，不是质变；真正的价值是确认 NUtE 比 TotalN 和叶氮浓度更适合做科研主线。

## 4. 泛化检查图表

表名：固定 group split 与未见品种 split 对比

| 评估口径 | R2 | RMSE | Pearson | 说明 |
|---|---:|---:|---:|---|
| 固定 group split | 0.460 | 10.251 | 待补图表时可省略 | 当前主结果 |
| 未见品种 10 次重复 | 0.379 | 10.537 | 0.619 | 测试品种不进训练，泄漏重叠 0 |

讲法：性能下降是正常且诚实的，说明新材料泛化更难；但仍显著好于 dummy，支持存在可迁移图像信号。

## 5. NUtE 等级筛查页

来源：
- `outputs/target_probe/nute_level_classification/NUTE_LEVEL_CLASSIFICATION.md`
- `CURRENT_BEST_RESULTS.md`

建议展示：
- accuracy 57.9%
- within-1 accuracy 93.7%
- QWK 0.572
- booster screening route QWK 可到 0.605，但不替代连续回归主模型

讲法：不要说模型能精确分三档；更稳的表述是“高/低 NUtE 潜力筛查较有价值，中间档存在边界模糊”。

## 6. 特征解释页

来源：
- `outputs/target_probe/nute_level_classification/FEATURE_EXPLAINABILITY.md`

建议图表：
- 按 color / texture / shape 分组的平均重要性排名
- 标出稳定进入 top-20 的颜色特征，例如 `f_index_g_ratio_skew`

讲法：当前树模型主要使用颜色、颜色分布和植被指数信号；这是模型解释，不是因果证明。

## 7. Demo 展示页

建议截图：
- 多图上传页面
- 每张图的原图和 mask/增强预览
- 叶片氮浓度结果
- NUtE 潜力等级结果
- 同一植株/同一小区模式选择

讲法：
- 叶片氮浓度：应用诊断原型
- NUtE：科研原型，输出低/中/高潜力更合适
- 多张同一植株图片：综合为该植株氮素状态
- 多个植株图片：综合为该小区/区域水平

## 8. 方法流程图

建议流程：

```text
图片文件名解析
  → plot / rep / nitrogen / view / plant
表型 Excel 匹配
  → Leaf N / TotalN / NUtE
黑背景叶片 mask
  → 颜色、植被指数、纹理、形态、黄化比例
无泄漏分组划分
  → fixed group split + unseen-variety stress test
模型训练
  → ExtraTrees / tree_vote / group route + U-Net
输出
  → 连续 NUtE + 低/中/高潜力
```

## 9. 老师可能追问的备用页

需要准备的问题：
- 为什么 NUtE 比 TotalN 更值得作为科研主线？
- R2 0.460 算不算高？
- 为什么未见品种 R2 下降到 0.379 仍有意义？
- U-Net 为什么还有用？
- 为什么不是直接预测自然田间整株？
- 这个模型能不能代替实验室测氮？

具体回答见：

```text
TEACHER_QA_AND_STORYLINE.md
```

