import matplotlib.pyplot as plt
import numpy as np

# ===== Requirement Analysis =====
def quadratic_weather_model(t, a, b, c):
    return a * (t**2) + b * t + c

# ===== System Design =====
coefficients = [
    (-0.15, 1.5, 28),   # Sprint 1
    (-0.16, 1.5, 27.5), # Sprint 2 (closer)
    (-0.17, 1.5, 27),   # Sprint 3
    (-0.18, 1.5, 26.5), # Sprint 4
]

times = np.linspace(0, 24, 200)  # smooth curve

# ===== Implementation =====
plt.figure(figsize=(7, 5))
for s, (a, b, c) in enumerate(coefficients, start=1):
    temps = [quadratic_weather_model(t, a, b, c) for t in times]
    
    # ===== Testing =====
    print(f"Sprint {s}: a={a}, b={b}, c={c}")
    for t, temp in zip([0, 6, 12, 18, 24], [quadratic_weather_model(t, a, b, c) for t in [0, 6, 12, 18, 24]]):
        print(f"  Time: {t} hrs -> Temp: {temp:.2f}°C")
    
    # ===== Deployment =====
    plt.plot(times, temps, label=f"Sprint {s}")

plt.title("Agile Model - Weather Prediction (4 Sprints)")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()

# ===== Save the figure =====
plt.savefig("weather_prediction_sprints.png", dpi=300, bbox_inches='tight')

# ===== Show the plot =====
plt.show()

