def quadratic_weather_model(time, a=1.0, b=-2.5, c=26):
    """Predict temperature using quadratic equation: a*t^2 + b*t + c"""
    return a * (time ** 2) + b * time + c

# ===== AGILE MODE =====
print("\n=== AGILE MODE ===")
# Quick sprints, immediate feedback
times_to_check = [0, 6, 12, 18, 24]

for sprint in range(1, 3):
    print(f"Sprint {sprint}:")
    for t in times_to_check:
        temp = quadratic_weather_model(t)
        print(f"Time: {t} hrs -> Temp: {temp:.2f}°C")
    print("---")
