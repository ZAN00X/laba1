import argparse
from calc.integration import FUNCTIONS
from calc.series import FORMULAS


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command", title="команды")

    solve_parser = subparsers.add_parser(
        "solve",
        help="решение линейного или квадратного уравнения",
        description="Решение уравнения Ax^2 + Bx + C = 0",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    stats_parser = subparsers.add_parser(
        "stats",
        help="вычисление показателей числовой последовательности",
        description="Статистические показатели последовательности чисел",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="путь к файлу с числами")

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

    return parser