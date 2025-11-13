# FLAM R&D Assignment — Curve Parameter Estimation (θ, M, X)

**Name:** NIRANJAN  
**Date:** 14 November 2025

---

## 🎯 Objective
Estimate parameters **θ, M, X** for the given parametric curve using the provided dataset `xy_data.csv`.

The parametric equation is:

```
x(t) = t*cos(θ) - e^(M*|t|) * sin(0.3t) * sin(θ) + X  
y(t) = 42 + t*sin(θ) + e^(M*|t|) * sin(0.3t) * cos(θ)
```

---

## 🧩 Methodology
1. Loaded `xy_data.csv` (observed 2D points).
2. Assumed the parameter `t` is uniformly spaced from 6 to 60.
3. Defined the model and minimized the **mean L1 distance** between predicted and observed points.
4. Used Python’s `scipy.optimize.minimize` with bounded ranges:
   - θ ∈ [0°, 50°]
   - M ∈ [-0.05, 0.05]
   - X ∈ [0, 100]

---

## 📊 Results

| Parameter | Value |
|----------|--------|
| θ (deg) | **30.04°** |
| M | **−0.00528** |
| X | **55.35** |
| Mean L1 Error | **18.84** |

---

## 📈 Visualization
![Fit Overlay](fit_overlay.png)

---

## 🧮 Final Parametric Equation

```
x(t) = t*cos(30.04°) - e^(-0.00528|t|)*sin(0.3t)*sin(30.04°) + 55.35
y(t) = 42 + t*sin(30.04°) + e^(-0.00528|t|)*sin(0.3t)*cos(30.04°)
```

Domain: `6 ≤ t ≤ 60`

---

## ⚙️ How to Run
```bash
pip install numpy scipy matplotlib pandas
python curve_fit.py
```

---

## 🧠 Notes
- Assumed `t` is uniform since not provided.
- L1 loss was chosen for robustness.
- Code is original and written by me.
