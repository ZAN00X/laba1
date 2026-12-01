import sys
from calc import equation, integration, series, stats
from cli import build_parser


def read_coefficients():
    values = []
    for name in ("A", "B", "C"):
        raw = input(f"Введите {name}: ")
        try:
            values.append(int(raw))
        except ValueError as err:
            raise ValueError("коэффициент не является целым числом") from err
    return values


def handle_solve(args):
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
    values = []
    for line in stream:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError as err:
                raise ValueError(f"{word} не является числом") from err
    return values


def read_numbers(path):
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
    values = read_numbers(args.input)
    for label, function, fmt in stats.REPORT:
        result = function(values)
        if result is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {result:{fmt}}")
    return 0


def handle_series(args):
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
    formula, result = integration.integrate(
        args.func, args.start, args.to, args.steps
    )
    print(formula)
    print(f"Значение интеграла: {result:.4f}")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
}


def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)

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