"""Алгоритмы сортировки массивов целых чисел."""

from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(a, b, descending):
    """Возвращает True, если пара (a, b) нарушает выбранный порядок."""
    if descending:
        return a < b
    return a > b


def bubble_sort(values, descending=False):
    """Сортирует список на месте методом пузырька."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        # Последние i элементов уже заняли свои места.
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        # Выходим раньше, если за проход не было ни одного обмена.
        if not swapped:
            break


def selection_sort(values, descending=False):
    """Сортирует список на месте методом выбора."""
    n = len(values)
    for i in range(n - 1):
        best = i
        # Ищем следующий подходящий элемент в неотсортированной части.
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        # Меняем его местами с текущей позицией i.
        values[i], values[best] = values[best], values[i]


def insertion_sort(values, descending=False):
    """Сортирует список на месте методом вставок."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        # Сдвигаем элементы вправо, освобождая место для current.
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting_sort(values, descending=False):
    """Сортирует список на месте методом подсчёта в диапазоне MIN_VALUE..MAX_VALUE."""
    # Считаем частоты каждого числа со смещением на MIN_VALUE.
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1
    k = 0
    indices = range(len(counts))
    # Для убывания обходим массив счётчиков с конца.
    if descending:
        indices = reversed(indices)
    # Перезаписываем исходный список в нужном порядке.
    for index in indices:
        value = index + MIN_VALUE
        for _ in range(counts[index]):
            values[k] = value
            k += 1


# Таблица доступных методов сортировки.
METHODS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "counting": counting_sort,
}