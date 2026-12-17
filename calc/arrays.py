"""Генерация, проверка и двоичный поиск в массивах целых чисел."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_count(count):
    """Проверяет, что количество элементов находится в диапазоне 1..MAX_COUNT."""
    if not (1 <= count <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def validate_bounds(low, high):
    """Проверяет допустимость границ генерации и условие low <= high."""
    if not (MIN_VALUE <= low <= MAX_VALUE and MIN_VALUE <= high <= MAX_VALUE):
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("минимальное значение больше максимального")


def validate_array(values):
    """Проверяет длину массива и попадание каждого элемента в диапазон."""
    validate_count(len(values))
    for value in values:
        if not (MIN_VALUE <= value <= MAX_VALUE):
            raise ValueError(f"элемент вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def validate_search_value(value):
    """Проверяет, что искомое число не превышает MAX_SEARCH по модулю."""
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"искомое значение вне диапазона -{MAX_SEARCH}..{MAX_SEARCH}")


def validate_sorted(values):
    """Проверяет, что массив упорядочен по неубыванию (по возрастанию)."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def fill_array(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт список из count случайных целых чисел в диапазоне [low, high]."""
    validate_count(count)
    validate_bounds(low, high)
    # Задаём начальное состояние генератора для воспроизводимости при переданном seed.
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def binary_search(values, target):
    """Ищет target в отсортированном списке и возвращает индекс с нуля или None."""
    left = 0
    right = len(values) - 1
    # На каждом шаге делим текущий отрезок поиска пополам.
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None