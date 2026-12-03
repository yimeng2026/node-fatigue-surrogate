# RUN_LOG — node-fatigue-surrogate

日期：2026-12-03 ｜ 环境：Windows，系统 Python（stdlib 3.11+），无 numpy 依赖

```
$ python verify_surrogate.py
HARNESS_OK = True
healthy   -> surrogate B≈-2.9685, heldout RMSE(log)=0.0055, baseline=0.4719, improve=98.8%, verdict=CLEARED
overfit   -> heldout RMSE(log)=0.5606, verdict=OVERFIT (harness 正确抓到)
synthetic = true

$ python test_verify.py
PASS test_healthy_beats_baseline
PASS test_overfit_detected
PASS test_no_fit_degenerate
ALL TESTS PASS (exit 0)
```

## 结论
方法侧（拟合 / held-out 复算 / 负对照 / 过拟合探针）已成立且可复算；
**数据侧未补** → 当前节点判定 = Indicator（方法达标、无真实材料留出证据），不作 externally_validated。
下一步：放入真实 S-N（train/test 分置 + 来源），重跑即产真实 results.json。
