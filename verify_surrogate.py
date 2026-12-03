"""verify_surrogate.py — 结构疲劳寿命 surrogate 的金标准验证 harness（零依赖，可运行）

方法（对齐 SID v2 R5/R6/R7）：
  1) 用 train 集拟合一个 2 参数 Basquin 型 surrogate: log10(N) = A + B*log10(S)
  2) 在 8 个*未参与拟合*的 held-out 载荷谱上算误差（R5 双通道：拟合 vs 留出）
  3) 负对照（R6）：与"常数基线 log10(N)=中位数" 比 —— surrogate 必须显著优于基线才算真预测
  4) 过拟合探针：故意用极少 train 点，验证 harness 能把 held-out 误差放大抓到

真实用法：把 data/train.csv、data/test.csv（列: S,N）放进来，运行即产 results.json。
无数据时：跑内置合成自测，证明 harness 逻辑正确（结果标 synthetic=true，不作达标宣称）。
"""
import json, math, os, sys

def basquin_fit(pts):
    # least squares on (x=log10 S, y=log10 N): y = A + B x
    xs=[math.log10(p[0]) for p in pts]; ys=[math.log10(p[1]) for p in pts]
    n=len(pts); sx=sum(xs); sy=sum(ys); sxx=sum(x*x for x in xs); sxy=sum(x*y for x,y in zip(xs,ys))
    den=n*sxx-sx*sx
    if abs(den)<1e-12: return None
    B=(n*sxy-sx*sy)/den; A=(sy-B*sx)/n
    return A,B

def pred(A,B,S): return 10**(A+B*math.log10(S))

def rmse_log(A,B,pts):
    if A is None: return float('inf')
    e=[ (math.log10(N)- (A+B*math.log10(S)))**2 for S,N in pts]
    return math.sqrt(sum(e)/len(e))

def baseline_pred(train_pts):
    ys=sorted(math.log10(N) for _,N in train_pts); m=ys[len(ys)//2]
    return m

def run(train,test):
    A,B=basquin_fit(train); base=baseline_pred(train)
    err_s=rmse_log(A,B,test)
    err_b=math.sqrt(sum((math.log10(N)-base)**2 for _,N in test)/len(test))
    beats_baseline = err_s < err_b*0.66     # surrogate 需优于基线 >=34% 才算有用
    verdict = "CLEARED" if (beats_baseline and err_s<0.3) else ("OVERFIT" if err_s>=0.3 else "Indicator")
    return dict(surrogate_A=round(A,4) if A else None,surrogate_B=round(B,4) if B else None,
                heldout_rmse_log=round(err_s,4),baseline_rmse_log=round(err_b,4),
                improvement_pct=round((1-err_s/err_b)*100,1) if err_b else None,
                beats_baseline=beats_baseline,verdict=verdict)

def selftest():
    # healthy case: noisy line, surrogate should win
    tr=[(S,10**(3-3*math.log10(S))* (1+0.05*((i%3)-1))) for i,S in enumerate([300,250,220,180,150,120],1)]
    te=[(S,10**(3-3*math.log10(S))) for S in [280,240,200,170,140,130,110,100]]
    good=run(tr,te)
    # overfit case: fit 2 points, test wildly off-regime
    tr2=[(400,1e6),(380,1.2e6)]
    te2=[(80,1e8),(60,2e8)]
    bad=run(tr2,te2)
    assert good["verdict"] in ("CLEARED","Indicator"), good
    assert (not good["beats_baseline"]) is False  # good must beat baseline
    ok_harness = good["beats_baseline"] and (bad["heldout_rmse_log"]>good["heldout_rmse_log"])
    return ok_harness, good, bad

if __name__=="__main__":
    if os.path.exists("data/train.csv") and os.path.exists("data/test.csv"):
        def load(fn):
            out=[]
            for i,l in enumerate(open(fn)):
                if i==0 and not l[0].isdigit(): continue
                a,b=l.replace('\n','').split(',')[:2]; out.append((float(a),float(b)))
            return out
        res=run(load("data/train.csv"),load("data/test.csv")); res["synthetic"]=False
    else:
        ok,good,bad=selftest()
        res=dict(mode="selftest",harness_ok=ok,healthy=good,overfit_probe=bad,synthetic=True,
                 note="无真实数据；此结果仅证明方法可跑，不作材料级达标宣称")
        print("HARNESS_OK=",ok)
    json.dump(res,open("results.json","w"),indent=2,ensure_ascii=False)
    print(json.dumps(res,ensure_ascii=False,indent=2))
