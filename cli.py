"""Настройка разбора параметров командной строки."""

import argparse
from calc.arrays import MAX_VALUE, MIN_VALUE
from calc.integration import FUNCTIONS
from calc.series import FORMULAS
from calc.sorting import METHODS


def build_parser():
    """Создаёт и настраивает разборщик параметров для всех команд приложения."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями, числовыми последовательностями и массивами",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command", title="команды")

    # Команда solve
    solve_parser = subparsers.add_parser(
        "solve",
        help="решение линейного или квадратного уравнения",
        description="Решение уравнения Ax^2 + Bx + C = 0",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    # Команда stats
    stats_parser = subparsers.add_parser(
        "stats",
        help="вычисление показателей числовой последовательности",
        description="Статистические показатели последовательности чисел",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="путь к файлу с числами")

    # Команда series
    series_parser = subparsers.add_parser(
        "series",
        help="вычисление суммы числового ряда",
        description="Сумма знакочередующегося числового ряда",
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(FORMULAS),
        help="имя ряда для суммирования",
    )
    stop_group = series_parser.add_mutually_exclusive_group(required=True)
    stop_group.add_argument(
        "--terms", type=int, help="количество слагаемых (от 1 до 10000)"
    )
    stop_group.add_argument(
        "--eps", type=float, help="точность вычисления (0 < eps <= 0.0001)"
    )

    # Команда integrate
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование функции",
        description="Численное интегрирование методом левых прямоугольников",
        allow_abbrev=False,
    )
    integrate_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(FUNCTIONS),
        help="имя подынтегральной функции",
    )
    integrate_parser.add_argument(
        "--from",
        dest="start",
        type=float,
        required=True,
        help="нижний предел интегрирования",
    )
    integrate_parser.add_argument(
        "--to",
        type=float,
        required=True,
        help="верхний предел интегрирования",
    )
    integrate_parser.add_argument(
        "--steps",
        type=int,
        required=True,
        help="количество шагов разбиения (от 1 до 100000)",
    )

    # Команда fill
    fill_parser = subparsers.add_parser(
        "fill",
        help="генерация списка случайных целых чисел",
        description="Создание массива случайных целых чисел",
        allow_abbrev=False,
    )
    fill_parser.add_argument(
        "-c", "--count", type=int, required=True, help="количество элементов"
    )
    fill_parser.add_argument(
        "--min",
        dest="low",
        type=int,
        default=MIN_VALUE,
        help="нижняя граница значений",
    )
    fill_parser.add_argument(
        "--max",
        dest="high",
        type=int,
        default=MAX_VALUE,
        help="верхняя граница значений",
    )
    fill_parser.add_argument(
        "--seed", type=int, default=None, help="начальное значение генератора"
    )
    fill_parser.add_argument(
        "-o", "--output", default=None, help="файл для сохранения массива"
    )

    # Команда sort
    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива целых чисел",
        description="Сортировка списка целых чисел выбранным методом",
        allow_abbrev=False,
    )
    sort_parser.add_argument(
        "-m",
        "--method",
        required=True,
        choices=sorted(METHODS),
        help="метод сортировки",
    )
    sort_parser.add_argument(
        "--order",
        choices=("asc", "desc"),
        default="asc",
        help="направление сортировки",
    )
    sort_parser.add_argument(
        "-i", "--input", default=None, help="файл с исходным массивом"
    )
    sort_parser.add_argument(
        "-o", "--output", default=None, help="файл для отсортированного массива"
    )

    # Команда search
    search_parser = subparsers.add_parser(
        "search",
        help="двоичный поиск в отсортированном массиве",
        description="Поиск элемента в массиве по возрастанию",
        allow_abbrev=False,
    )
    search_parser.add_argument(
        "-v", "--value", type=int, required=True, help="искомое целое число"
    )
    search_parser.add_argument(
        "-i", "--input", default=None, help="файл с массивом по возрастанию"
    )

    return parser