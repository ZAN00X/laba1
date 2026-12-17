"""Статистические показатели числовой последовательности."""

import math

MAX_COUNT = 20
MAX_ABS = 10000.0


def validate_numbers(values):
    """Проверяет длину списка, конечность и диапазон всех чисел."""
    if not values:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError(f"количество чисел превышает {MAX_COUNT}")

    for value in values:
        # Отдельно отсекаем NaN и бесконечности.
        if not math.isfinite(value):
            raise ValueError("число не является конечным")
        if abs(value) > MAX_ABS:
            raise ValueError("число вне допустимого диапазона")


def count(values):
    """Возвращает количество элементов."""
    return len(values)


def total_sum(values):
    """Вычисляет сумму элементов."""
    result = 0.0
    for value in values:
        result += value
    return result


def mean(values):
    """Вычисляет среднее арифметическое."""
    return total_sum(values) / len(values)


def sum_squares(values):
    """Вычисляет сумму квадратов элементов."""
    result = 0.0
    for value in values:
        result += value * value
    return result


def rms(values):
    """Вычисляет среднее квадратическое."""
    return math.sqrt(sum_squares(values) / len(values))


def sum_sq_dev(values):
    """Вычисляет сумму квадратов отклонений от среднего в два прохода."""
    # Сначала находим среднее, чтобы избежать потери точности при вычитании.
    avg = mean(values)
    result = 0.0
    for value in values:
        diff = value - avg
        result += diff * diff
    return result


def variance(values):
    """Вычисляет дисперсию по N."""
    return sum_sq_dev(values) / len(values)


def rms_dev(values):
    """Вычисляет среднее квадратическое отклонение (СКО)."""
    return math.sqrt(variance(values))


def std_dev(values):
    """Вычисляет стандартное отклонение по N - 1 или None при N < 2."""
    if len(values) < 2:
        return None
    return math.sqrt(sum_sq_dev(values) / (len(values) - 1))


def minimum(values):
    """Находит наименьшее значение в списке."""
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result


def maximum(values):
    """Находит наибольшее значение в списке."""
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result


def count_positive(values):
    """Считает количество положительных чисел."""
    result = 0
    for value in values:
        if value > 0:
            result += 1
    return result


def count_negative(values):
    """Считает количество отрицательных чисел."""
    result = 0
    for value in values:
        if value < 0:
            result += 1
    return result


# Таблица вывода: (подпись, функция, формат).
REPORT = [
    ("Количество", count, "d"),
    ("Сумма", total_sum, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_squares, ".3f"),
    ("Ср. кв.", rms, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", rms_dev, ".3f"),
    ("Станд. откл.", std_dev, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", count_positive, "d"),
    ("Отрицательных", count_negative, "d"),
]