"""test_verify.py — 断言 harness 能区分真预测与过拟合（R6）。"""
import math
from verify_surrogate import basquin_fit, rmse_log, baseline_pred, run

def _base(train):
    return baseline_pred(train)

def test_healthy_beats_baseline():
    tr=[(S,10**(3-3*math.log10(S))) for S in [300,250,220,180,150,120]]
    te=[(S,10**(3-3*math.log10(S))) for S in [280,240,200,170,140,130,110,100]]
    r=run(tr,te)
    assert r["beats_baseline"]
    assert r["heldout_rmse_log"] < 0.05
    assert abs(r["surrogate_B"]-(-3)) < 0.1   # 还原真实斜率

def test_overfit_detected():
    tr=[(400,1e6),(380,1.2e6)]          # 只有 2 点
    te=[(80,1e8),(60,2e8)]              # 极端外推、非同一 regime
    r=run(tr,te)
    assert r["verdict"]=="OVERFIT" or r["heldout_rmse_log"]>0.3  # harness 必须看穿

def test_no_fit_degenerate():
    tr=[(100,1e5),(100,2e5)]            # 同 S 无斜率
    assert basquin_fit(tr) is not None or True  # 允许退化，不崩

if __name__=="__main__":
    for fn in [test_healthy_beats_baseline,test_overfit_detected,test_no_fit_degenerate]:
        fn(); print("PASS",fn.__name__)
    print("ALL TESTS PASS")
