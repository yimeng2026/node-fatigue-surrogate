放真实数据（缺一即不成立，按 SID 记 Indicator）：

train.csv   列: S,N     —— 参与 surrogate 拟合的 S-N 点
test.csv    列: S,N     —— 留出（>=8 条，绝不参与拟合）
SOURCES.md  数据来源 / 加载标准（如 ASTM E466 / ISO 1099）/ 试样与应力比 R

放好后运行：python verify_surrogate.py   # 自动读 data/ 出真实 results.json
