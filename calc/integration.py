import math

MIN_STEPS = 1
MAX_STEPS = 100000


def f_ratio(x):
    return x / (x + 1)


def f_root(x):
    return math.sqrt(x * x + 1)


FUNCTIONS = {
    "ratio": (f_ratio, "F(x) = x / (x + 1)", 0.0, 20.0, True),
    "root": (f_root, "F(x) = sqrt(x^2 + 1)", -5.0, 5.0, False),
}


def validate_integration(func_name, start, end, steps):
    if not (math.isfinite(start) and math.isfinite(end)):
        raise ValueError("предел интегрирования не является конечным числом")
    if start >= end:
        raise ValueError("начальный предел не меньше конечного")

    _, _, low, high, inclusive = FUNCTIONS[func_name]
    if inclusive:
        in_bounds = low <= start and end <= high
    else:
        in_bounds = low < start and end < high

    if not in_bounds:
        raise ValueError("предел вне промежутка")

    if not (MIN_STEPS <= steps <= MAX_STEPS):
        raise ValueError("количество шагов вне диапазона")


def integrate(func_name, start, end, steps):
    validate_integration(func_name, start, end, steps)
    func, formula, _, _, _ = FUNCTIONS[func_name]

    dx = (end - start) / steps
    total = 0.0
    for i in range(steps):
        x = start + i * dx
        total += func(x) * dx

    return formula, total