# Define the quadratic weather model function
def quadratic_weather_model(time, a=1.0, b=-2.5, c=26):
    """Predict temperature using quadratic equation: a*t^2 + b*t + c"""
    return a * (time ** 2) + b * time + c



