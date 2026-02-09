# when-to-commit ❤️📊

**An empirical study of optimal stopping in sequential partner selection**

Choosing when to commit is a classic **optimal stopping problem**: options arrive sequentially ⏳, decisions are irreversible 🚪❌, and only relative comparisons are possible.

This project models that process and empirically verifies a well-known result from probability theory:

> 🔍 The optimal strategy is to reject the first ~37% of options, then  
> 💍 commit to the first option that exceeds all previous ones.

Using **Monte Carlo simulation 🎲**, we show that both the optimal stopping point and the maximum probability of success converge to  
**1/e ≈ 0.37 📈** as the number of options increases.

---

## Problem Setup 🧠
- Fixed number of potential partners \(N\)
- Random arrival order 🔀
- Relative ranking only (no absolute scores)
- No recall after rejection 🚫
- Goal: maximize the probability of choosing the best partner ⭐

---

## Method 🧪
- Model partner quality as a latent total ordering
- Sample random arrival permutations 🎯
- Apply an optimal stopping rule
- Estimate success probability via Monte Carlo averaging
- Compare empirical results with theoretical predictions 📐

---

## Result 📊
As \(N\) increases:
- Optimal stopping fraction → **~0.37**
- Maximum success probability → **~0.37**
- Simulation closely matches theory ✅

---

## Run ▶️
```bash
pip install -r requirements.txt
python experiments/run_multi_N.py