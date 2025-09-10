# Version 1: Hardcoded coefficients and time

def quadratic_weather(a, b, c, t):
    return a * (t ** 2) + b * t + c

# Hardcoded values
a, b, c, t = 1.0, -2.5, 26, 4
temp = quadratic_weather(a, b, c, t)

print(f"Temperature at time {t} hrs = {temp:.2f} °C")
