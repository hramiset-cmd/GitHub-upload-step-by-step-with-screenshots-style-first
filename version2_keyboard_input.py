# Version 2: Keyboard input

def weather_model(a, b, c, t):
    return a * (t ** 2) + b * t + c

print("Enter values for a, b, c and time:")
a = float(input("Coefficient a: "))
b = float(input("Coefficient b: "))
c = float(input("Coefficient c: "))
t = float(input("Time (hour/day): "))

result = weather_model(a, b, c, t)
print("Predicted Temperature =", round(result, 2), "°C")
