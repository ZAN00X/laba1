import math

MAX_COUNT = 20
MAX_ABS = 10000.0


def validate_numbers(values):
    if not values:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError("количество чисел превышает 20")

    for value in values:
        if not math.isfinite(value):
            raise ValueError("число не является конечным")
        if abs(value) > MAX_ABS:
            raise ValueError("число вне допустимого диапазона")


def count(values):
    return len(values)


def total_sum(values):
    result = 0.0
    for value in values:
        result += value
    return result


def mean(values):
    return total_sum(values) / len(values)


def sum_squares(values):
    result = 0.0
    for value in values:
        result += value * value
    return result


def rms(values):
    return math.sqrt(sum_squares(values) / len(values))


def sum_sq_dev(values):
    avg = mean(values)
    result = 0.0
    for value in values:
        diff = value - avg
        result += diff * diff
    return result


def variance(values):
    return sum_sq_dev(values) / len(values)


def rms_dev(values):
    return math.sqrt(variance(values))


def std_dev(values):
    if len(values) < 2:
        return None
    return math.sqrt(sum_sq_dev(values) / (len(values) - 1))


def minimum(values):
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result


def maximum(values):
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result


def count_positive(values):
    result = 0
    for value in values:
        if value > 0:
            result += 1
    return result


def count_negative(values):
    result = 0
    for value in values:
        if value < 0:
            result += 1
    return result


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