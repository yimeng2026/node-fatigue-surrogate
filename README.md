# node-fatigue-surrogate — L2 金标准节点 #1


> [!IMPORTANT]
> **🔒 本仓已归档（只读）** · `Python` · 最后推送 2026-12-03 · 8 次提交 · **SID 金标准节点**
> 内容保留作历史追溯；最新有效版本见 [garden-registry](https://github.com/yimeng2026/garden-registry)。
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

> 状态：**方法已可运行、自测通过；缺真实 S‑N 数据 → 未达"材料级达标"，按 SID 记 `Indicator/Suspended`**。
> 本仓是 SID v2 生态第一个工程域 L2 节点，用作其它节点的复制形状。许可 MIT。

## 一句话
用 `verify_surrogate.py` 检验"一个结构疲劳寿命 surrogate 是否真预测"：拟合(N 条 S‑N 点) → 在**未参与拟合的留出工况**上算误差 → 与**常数基线**做负对照 → 判 CLEARED / Indicator / OVERFIT。

## 判据（对齐 SID v2）
- **R5 双通道**：surrogate 拟合 vs held-out 复算，分歧必须小。
- **R6 自我否证**：内置 `overfit_probe`（2 点拟合极端外推），harness 必须把它判成 OVERFIT；不能抓到 = harness 假。
- **R7 六件套**：README / verify_surrogate.py / test_verify.py / results.json / RUN_LOG.md / 本文件齐备。
- **R8 溯源**：真实数据须随 `data/train.csv`、`data/test.csv` 留存（含来源）。

## 已验证（本仓自带合成自测，`python verify_surrogate.py`）
| 用例 | surrogate | 留出 RMSE(log) | 基线 RMSE | 判定 |
|---|---|---|---|---|
| healthy（6 训练/8 留出，真 B=−3） | B≈−2.97 | 0.0055 | 0.472 | **CLEARED** |
| overfit_probe（2 训练/外推） | B≈−3.55 | 0.561 | 2.08 | **OVERFIT**（被正确抓到） |

> 合成结果，`synthetic=true`，**不作材料级达标宣称**——它只证明方法能真预测、也能真否证。

## 要变成"真·金标准节点"还缺什么（升级 Metric 的唯一路径）
1. 放入真实 S‑N 数据（train/test 分开，来源写进 `data/SOURCES.md`）；
2. `python verify_surrogate.py` 自动读 `data/`，产真实 `results.json`；
3. held-out 显著优于基线 **且** 有独立第三方复核（外部收讫）→ 方可升 `externally_validated`；
4. 追加 `registry` 条目（见下），并入 evidence-schema 脊柱。

## registry 接入
`node-registry-entry.json` 字段对齐 `evidence-schema: schemas/evidence-record`，可直接并入 `registry/incompleteness-breakpoints.json`。

## 运行
```bash
python verify_surrogate.py      # 自测（无数据）或读 data/ 出真结果
python -m pytest test_verify.py # 断言 harness 能区分 CLEARED/OVERFIT
```

## 诚实边界
这是**方法容器**，不是已成立的材料结论。当前 verdict = Indicator（方法达标、数据待补）；任何"已达预测力"的表述都需真实留出复算 + 外部收讫支撑（命题四，不跳级）。
