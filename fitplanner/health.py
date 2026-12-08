import math

def calculate_bmi(height_cm: float, weight_kg: float):
    if not all(math.isfinite(v) and v > 0 for v in (height_cm, weight_kg)):
        raise ValueError("Height and weight must be positive finite numbers.")
    h2 = (height_cm / 100) ** 2
    return round(weight_kg / h2, 2), round(18.5 * h2, 1), round(24.9 * h2, 1)
