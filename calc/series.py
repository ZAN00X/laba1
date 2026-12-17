"""Суммирование знакочередующихся числовых рядов."""

import math

MAX_TERMS = 10000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100000
DIGITS = math.ceil(-math.log10(MAX_EPS))


def sign(n):
    """Возвращает +1 для нечётных и -1 для чётных номеров."""
    return -1 if n % 2 == 0 else 1


def term_third(n):
    """Вычисляет n-е слагаемое ряда 1/3 - 1/6 + 1/9 - ..."""
    return sign(n) / (3 * n)


def term_sqplus(n):
    """Вычисляет n-е слагаемое ряда 1/(1^2+1) - 1/(2^2+1) + ..."""
    return sign(n) / (n * n + 1)


# Таблица рядов: имя -> (функция слагаемого, текст формулы).
FORMULAS = {
    "third": (term_third, "S = 1/3 - 1/6 + 1/9 - 1/12 + ..."),
    "sqplus": (term_sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
}


def validate_terms(count):
    """Проверяет допустимость количества слагаемых."""
    if not (1 <= count <= MAX_TERMS):
        raise ValueError("количество слагаемых вне диапазона")


def validate_eps(eps):
    """Проверяет конечность и допустимый диапазон точности eps."""
    if not (math.isfinite(eps) and 0 < eps <= MAX_EPS):
        raise ValueError("точность вне диапазона")


def sum_by_terms(term_func, count):
    """Суммирует первые count слагаемых ряда."""
    validate_terms(count)
    total = 0.0
    for n in range(1, count + 1):
        total += term_func(n)
    return total, count


def sum_by_eps(term_func, eps):
    """Суммирует ряд, пока модуль очередного слагаемого не станет меньше eps."""
    validate_eps(eps)
    total = 0.0
    n = 0
    while True:
        n += 1
        value = term_func(n)
        total += value
        if abs(value) < eps:
            return total, n
        # Защита от бесконечного цикла при слишком малом eps.
        if n >= MAX_ITERATIONS:
            raise ValueError("точность не достигнута")