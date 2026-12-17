"""Точка входа консольного приложения mathtool."""

import sys
import time
from calc import arrays, equation, integration, series, sorting, stats
from cli import build_parser


def read_coefficients():
    """Запрашивает целые коэффициенты A, B и C с клавиатуры."""
    values = []
    for name in ("A", "B", "C"):
        raw = input(f"Введите {name}: ")
        try:
            values.append(int(raw))
        except ValueError as err:
            raise ValueError("коэффициент не является целым числом") from err
    return values


def handle_solve(args):
    """Обрабатывает команду solve."""
    coeffs = (args.a, args.b, args.c)
    if all(value is None for value in coeffs):
        a, b, c = read_coefficients()
    elif any(value is None for value in coeffs):
        raise ValueError("укажите все три коэффициента либо ни одного")
    else:
        a, b, c = coeffs

    kind, discriminant, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if discriminant is not None:
        print(f"Дискриминант: {discriminant}")

    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0


def parse_stream(stream):
    """Читает слова из текстового потока и преобразует их в float."""
    values = []
    for line in stream:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError as err:
                raise ValueError(f"{word} не является числом") from err
    return values


def read_numbers(path):
    """Получает и проверяет список чисел из файла или stdin для команды stats."""
    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                values = parse_stream(handle)
        except OSError as err:
            raise OSError("файл не открывается") from err
    else:
        values = parse_stream(sys.stdin)

    stats.validate_numbers(values)
    return values


def handle_stats(args):
    """Обрабатывает команду stats, выводя показатели по таблице stats.REPORT."""
    values = read_numbers(args.input)
    for label, function, fmt in stats.REPORT:
        result = function(values)
        if result is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {result:{fmt}}")
    return 0


def handle_series(args):
    """Обрабатывает команду series."""
    term_func, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        total, count = series.sum_by_terms(term_func, args.terms)
    else:
        total, count = series.sum_by_eps(term_func, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    """Обрабатывает команду integrate."""
    formula, result = integration.integrate(
        args.func, args.start, args.to, args.steps
    )
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


def read_array(path):
    """Читает и проверяет массив целых чисел из файла или с клавиатуры."""
    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError as err:
            raise OSError("файл не открывается") from err
    else:
        # Подсказку выводим в stderr; ввод заканчивается пустой строкой или EOF.
        print("Введите целые числа:", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)

    # Разрешаем разделители в виде пробельных символов и запятых.
    words = text.replace(",", " ").split()
    values = []
    for word in words:
        try:
            values.append(int(word))
        except ValueError as err:
            raise ValueError(f"{word} не является целым числом") from err

    arrays.validate_array(values)
    return values


def write_array(path, values):
    """Записывает массив одной строкой в файл в кодировке UTF-8."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(" ".join(str(x) for x in values) + "\n")
    except OSError as err:
        raise OSError("файл не записывается") from err


def output_array(path, values):
    """Сохраняет массив в файл с отчётом о записи либо выводит его на экран."""
    if path is not None:
        write_array(path, values)
        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(" ".join(str(x) for x in values))


def measure(name, operation, parameters):
    """Измеряет время выполнения операции и выводит результат в stderr."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    """Обрабатывает команду fill."""
    values = arrays.fill_array(args.count, args.low, args.high, args.seed)
    output_array(args.output, values)
    return 0


def handle_sort(args):
    """Обрабатывает команду sort и измеряет только время самой сортировки."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, [values, descending])
    output_array(args.output, values)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Обрабатывает команду search."""
    arrays.validate_search_value(args.value)
    values = read_array(args.input)
    arrays.validate_sorted(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    # Для вывода переводим индекс из 0-based в 1-based.
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


# Таблица обработчиков команд.
HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}


def main(argv):
    """Разбирает аргументы, вызывает обработчик команды и перехватывает ошибки."""
    parser = build_parser()
    args = parser.parse_args(argv)

    # Без указанной команды выводим общую справку с кодом 0.
    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))