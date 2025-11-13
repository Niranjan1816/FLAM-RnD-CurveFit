import numpy as np
import pandas as pd
from math import pi
from scipy.optimize import minimize
import matplotlib.pyplot as plt

# Load data (expects xy_data.csv in same folder)
df = pd.read_csv("xy_data.csv")
x_obs = df["x"].values
y_obs = df["y"].values

# Create t assuming uniform sampling from 6 to 60
t = np.linspace(6, 60, len(df))

def model(theta, M, X):
    e = np.exp(M * np.abs(t))
    s = np.sin(0.3 * t)
    x = t * np.cos(theta) - e * s * np.sin(theta) + X
    y = 42 + t * np.sin(theta) + e * s * np.cos(theta)
    return x, y

def loss(params):
    theta, M, X = params
    x_pred, y_pred = model(theta, M, X)
    d = np.sqrt((x_pred - x_obs)**2 + (y_pred - y_obs)**2)
    return np.mean(np.abs(d))  # Mean L1 distance

# Bounds for parameters
bounds = [
    (0, 50 * pi / 180),   # θ in radians
    (-0.05, 0.05),        # M
    (0, 100)              # X
]

# Starting point
initial_guess = np.array([30 * pi / 180, -0.005, 55.0])

# Optimize
res = minimize(loss, initial_guess, bounds=bounds, method="Powell")

theta, M, X = res.x

print("Fitted Parameters:")
print("theta (rad):", theta)
print("theta (deg):", theta * 180 / pi)
print("M:", M)
print("X:", X)
print("Mean L1 error:", res.fun)

# Plot result
x_pred, y_pred = model(theta, M, X)

plt.figure(figsize=(6,6))
plt.plot(x_obs, y_obs, ".", markersize=1, label="Observed")
plt.plot(x_pred, y_pred, "-", label="Predicted")
plt.legend()
plt.title("Curve Fit Result")
plt.xlabel("x")
plt.ylabel("y")
plt.gca().set_aspect("equal", adjustable="box")
plt.savefig("fit_overlay.png", dpi=150)
plt.show()
