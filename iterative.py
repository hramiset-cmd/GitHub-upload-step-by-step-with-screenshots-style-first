# Define the quadratic weather model function
def quadratic_weather_model(time, a=1.0, b=-2.5, c=26):
    """Predict temperature using quadratic equation: a*t^2 + b*t + c"""
    return a * (time ** 2) + b * time + c

print("\n=== ITERATIVE MODE ===")
# Small updates in multiple cycles
for iteration in range(1, 4):
    print(f"Iteration {iteration}:")
    for hour in range(0, 25, 12):  # every 12 hours
        temp = quadratic_weather_model(hour)
        print(f"Time: {hour} hrs -> Temp: {temp:.2f}°C")
    print("---")
