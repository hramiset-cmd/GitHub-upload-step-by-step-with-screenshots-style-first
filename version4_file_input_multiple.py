# Version 4: File input (multiple sets)

def predict(a, b, c, t):
    return a * (t ** 2) + b * t + c

with open("input_many.txt") as f:
    for line in f:
        a, b, c, t = map(float, line.split())
        temp = predict(a, b, c, t)
        print(f"a={a}, b={b}, c={c}, t={t} → Temp = {temp:.2f} °C")
