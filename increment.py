def quadratic_weather_model(time, a=1.0, b=-2.5, c=26):
    """Predict temperature using quadratic equation: a*t^2 + b*t + c"""
    return a * (time ** 2) + b * time + c

# ===== INCREMENTAL MODE =====
print("\n=== INCREMENTAL MODE ===")
# Incremental updates every few hours
for iteration in range(1, 4):  # 3 incremental updates
    print(f"Iteration {iteration}:")
    for hour in range(0, 25, 6):  # every 6 hours
        temp = quadratic_weather_model(hour)
        print(f"Time: {hour} hrs -> Temp: {temp:.2f}°C")
    print("---")
