# Version 3: File input (single set of values)

with open("input_one.txt") as f:
    values = [float(x.strip()) for x in f.readlines()]

a, b, c, t = values
temperature = a * (t ** 2) + b * t + c

print(f"For time {t} hrs, Predicted Temperature = {temperature:.2f} °C")
