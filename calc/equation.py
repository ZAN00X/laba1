"""Решение линейных и квадратных уравнений."""

import math

MAX_VALUE = 10000


def validate_coefficients(coefficients):
    """Проверяет, что коэффициенты не превышают MAX_VALUE по модулю."""
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")


def solve(a, b, c):
    """Решает уравнение Ax^2 + Bx + C = 0 и возвращает тип, дискриминант и корни."""
    validate_coefficients({"A": a, "B": b, "C": c})

    if a == 0 and b == 0:
        raise ValueError("это не уравнение")

    # Линейный случай: прибавление 0.0 убирает -0.0.
    if a == 0:
        root = -c / b + 0.0
        return "линейное", None, [root]

    # Вычисляем дискриминант и определяем число действительных корней.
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