import math

MAX_VALUE = 10000


def validate_coefficients(coefficients):
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")


def solve(a, b, c):
    validate_coefficients({"A": a, "B": b, "C": c})

    if a == 0 and b == 0:
        raise ValueError("это не уравнение")

    if a == 0:
        root = -c / b + 0.0
        return "линейное", None, [root]

    discriminant = b * b - 4 * a * c
    if discriminant > 0:
        sqrt_d = math.sqrt(discriminant)
        x1 = (-b + sqrt_d) / (2 * a) + 0.0
        x2 = (-b - sqrt_d) / (2 * a) + 0.0
        return "квадратное", discriminant, [x1, x2]

    if discriminant == 0:
        root = -b / (2 * a) + 0.0
        return "квадратное", discriminant, [root]

    return "квадратное", discriminant, []