import matplotlib.pyplot as plt
import numpy as np

# ===== Requirement Analysis =====
# Quadratic model: T(t) = a*t² + b*t + c
a, b, c = -0.2, 1.5, 24  # coefficients

# ===== System Design =====
def quadratic_weather_model(t):
    return a * (t**2) + b * t + c

# ===== Implementation =====
times = np.arange(0, 25, 1)  # every hour in a day
temps = [quadratic_weather_model(t) for t in times]

# ===== Testing =====
for t, temp in zip(range(0, 25, 6), temps[::6]):
    print(f"Time: {t} hrs -> Predicted Temp: {temp:.2f}°C")

# ===== Deployment: Graph only =====
plt.figure(figsize=(8, 5))
plt.plot(times, temps, marker='o', linestyle='-', color='b', label="Predicted Temp")
plt.title("Weather Prediction using Quadratic Model (Waterfall Approach)")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.show()

