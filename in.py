import matplotlib.pyplot as plt
import numpy as np
import os

# ====== Create output directory if it doesn't exist ======
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# ===== Requirement Analysis =====
def quadratic_weather_model(t, a, b, c):
    return a * (t**2) + b * t + c

# ===== System Design =====
coefficients = [
    (-0.15, 1.5, 28),  # Increment 1 (high curve)
    (-0.18, 1.5, 26),  # Increment 2 (medium curve)
    (-0.20, 1.5, 24),  # Increment 3 (low curve, final)
]
times = np.linspace(0, 24, 200)

# ===== Implementation =====
plt.figure(figsize=(7, 5))
for idx, (a, b, c) in enumerate(coefficients, start=1):
    temps = [quadratic_weather_model(t, a, b, c) for t in times]
    
    # ===== Testing =====
    print(f"Increment {idx}: a={a}, b={b}, c={c}")
    for t in [0, 6, 12, 18, 24]:
        temp = quadratic_weather_model(t, a, b, c)
        print(f"  Time: {t} hrs -> Temp: {temp:.2f}°C")
    
    # ===== Deployment =====
    plt.plot(times, temps, label=f"Increment {idx}")

plt.title("Incremental Model - Weather Prediction (Curves)")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()

# ===== Save the figure permanently to the 'output' directory =====
file_path = os.path.join(output_dir, "incremental_weather_prediction.png")
plt.savefig(file_path, dpi=300, bbox_inches='tight')
print(f"Graph saved permanently at: {file_path}")

# ===== Show the plot =====
plt.show()



