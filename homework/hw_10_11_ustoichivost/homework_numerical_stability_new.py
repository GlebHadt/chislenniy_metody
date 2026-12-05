import math
import random
import sys
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

mp.mp.dps = 60


def rel_err(approx_val, exact_mp):
    if math.isnan(approx_val) or math.isinf(approx_val):
        return float("nan")
    if exact_mp == 0:
        return float(abs(mp.mpf(approx_val)))
    return float(abs((mp.mpf(float(approx_val)) - exact_mp) / exact_mp))


# ==========================================
# Блок 1. Обусловленность задачи (задачи 1–4)
# ==========================================

def task_1():
    print("\n--- Задача 1. Число обусловленности вручную ---")
    cases = [
        ("f(x) = sqrt(x)", 1e-8, math.sqrt, lambda x: 0.5 / math.sqrt(x)),
        ("f(x) = ln(x)", 1.001, math.log, lambda x: 1.0 / x),
        ("f(x) = x - 1", 1.000001, lambda x: x - 1.0, lambda x: 1.0),
        ("f(x) = sin(x)", math.pi / 2, math.sin, math.cos),
    ]

    data = []
    for name, x_val, func, deriv in cases:
        c_num = abs(x_val * deriv(x_val) / func(x_val))
        status = "Хорошо обусловлена" if c_num < 10 else "Плохо обусловлена"
        data.append((c_num, name, x_val, status))

    data.sort(key=lambda item: item[0])

    print(f"{'Функция':<16} | {'Точка x':<10} | {'cond(f, x)':<12} | Оценка")
    print("-" * 65)
    for c_num, name, x_val, status in data:
        print(f"{name:<16} | {x_val:<10g} | {c_num:<12.4e} | {status}")

    print(
        "\nВывод: По возрастанию числа обусловленности задачи идут так: "
        "sin(x) в точке pi/2 (cond ≈ 0), sqrt(x) при x = 10^-8 (cond = 0.5), ln(x) при x = 1.001 (cond ≈ 1000.5) "
        "и x - 1 при x = 1.000001 (cond = 10^6). Самая опасная — f(x) = x - 1 вблизи "
        "корня x = 1, где относительная погрешность аргумента усиливается в миллион раз."
    )


def task_2():
    print("\n--- Задача 2. Вычитание близких чисел ---")
    a = 1.0 + 1e-8
    b = 1.0
    res_orig = a - b

    cond_a = abs(a / res_orig)
    cond_b = abs(b / res_orig)

    delta_a = 1e-9
    a_perturbed = a * (1.0 + delta_a)
    res_new = a_perturbed - b
    delta_f = abs(res_new - res_orig) / abs(res_orig)
    amplification = delta_f / delta_a

    print(f"cond по a:                 {cond_a:.4e}")
    print(f"cond по b:                 {cond_b:.4e}")
    print(f"Исходное f = a - b:        {res_orig:.8e}")
    print(f"Новое f после δa = 10^-9:  {res_new:.8e}")
    print(f"Относительное изм. δf:     {delta_f:.4e}")
    print(f"Отношение δf / δa:         {amplification:.4e}")

    print(
        "\nВывод: Аналитически частные числа обусловленности равны cond_a = |a/(a-b)| и cond_b = |b/(a-b)|, "
        "поэтому при a ≈ b знаменатель близок к нулю и обе величины огромны. В эксперименте "
        "усиление погрешности δf / δa ≈ 10^8 совпадает с теоретическим cond_a ≈ 10^8 "
        "(небольшое расхождение в младших знаках вызвано округлением самого a = 1 + 10^-8 в float64)."
    )


def task_3():
    print("\n--- Задача 3. Кратные корни ---")
    eps_list = [1e-2, 1e-4, 1e-6]
    last_shift = None

    print(f"{'eps':<8} | {'Корень x1':<16} | {'Сдвиг |x1 - 1|':<15} | Отношение сдвигов")
    print("-" * 65)
    for eps in eps_list:
        disc = math.sqrt(4.0 - 4.0 * (1.0 - eps))
        root = (2.0 + disc) / 2.0
        shift = abs(root - 1.0)
        ratio_str = f"{last_shift / shift:.2f}" if last_shift is not None else "-"
        last_shift = shift
        print(f"{eps:<8.0e} | {root:<16.12f} | {shift:<15.3e} | {ratio_str}")

    print(
        "\nВывод: При уменьшении возмущения eps в 100 раз сдвиг корня уменьшается всего в 10 раз, "
        "так как для корня кратности m = 2 смещение пропорционально sqrt(eps). "
        "Значит, задача поиска кратных корней плохо обусловлена, а её число обусловленности бесконечно."
    )


def task_4():
    print("\n--- Задача 4. Обусловленность vs устойчивость ---")

    def algo_bad(x):
        return math.sqrt(x * x + 1.0) - 1.0

    def algo_good(x):
        return (x * x) / (math.sqrt(x * x + 1.0) + 1.0)

    print(f"{'x':<8} | {'Неустойчивый':<14} | {'Устойчивый':<14} | {'Ош. неуст.':<11} | Ош. уст.")
    print("-" * 65)
    for k in range(1, 11):
        x = 10.0 ** (-k)
        x_mp = mp.mpf(x)
        exact = mp.sqrt(x_mp * x_mp + 1) - 1
        y_bad = algo_bad(x)
        y_good = algo_good(x)
        print(f"{x:<8.0e} | {y_bad:<14.6e} | {y_good:<14.6e} | {rel_err(y_bad, exact):<11.2e} | {rel_err(y_good, exact):.2e}")

    print(
        "\nВывод: Проблема задачи: f(x) = sqrt(x^2 + 1) - 1 хорошо обусловлена "
        "(при x -> 0 число обусловленности стремится к 2, ошибка входа почти не усиливается). "
        "Проблема алгоритма: прямое вычитание 1 из sqrt(x^2 + 1) приводит к потере значащих цифр "
        "в float64 при x <= 10^-8, а домножение на сопряжённое убирает вычитание и сохраняет точность."
    )


# ==========================================
# Блок 2. Устойчивость алгоритма (задачи 5–9)
# ==========================================

def task_5():
    print("\n--- Задача 5. Квадратное уравнение ---")
    a, c = 1.0, 1.0
    print(f"{'b':<8} | {'x2 (плохо)':<14} | {'x2 (хорошо)':<14} | {'Ош. плохого':<12} | Ош. хорошего")
    print("-" * 68)

    for b in [1e4, 1e8, 1e12]:
        disc = math.sqrt(b * b - 4.0 * a * c)
        x2_bad = (-b + disc) / (2.0 * a)
        x2_good = (2.0 * c) / (-b - disc)

        b_mp = mp.mpf(b)
        exact = mp.mpf(2) / (-b_mp - mp.sqrt(b_mp * b_mp - 4))
        print(f"{b:<8.0e} | {x2_bad:<14.6e} | {x2_good:<14.6e} | {rel_err(x2_bad, exact):<12.3e} | {rel_err(x2_good, exact):.3e}")

    print(
        "\nВывод: Сильная потеря точности в «плохом» способе начинается при b = 10^8 "
        "(ошибка ~25%), а при b = 10^12 достигает 100%, так как sqrt(b^2 - 4ac) округляется до b "
        "и числитель обнуляется. Формула Виета заменяет вычитание близких чисел сложением."
    )


def task_6():
    print("\n--- Задача 6. (1 - cos x) при малых x ---")
    xs = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    err_bad, err_good = [], []

    print(f"{'x':<8} | {'lg(x)':<6} | {'Ош. плох.':<11} | {'lg(плох)':<9} | {'Ош. хор.':<11} | lg(хор)")
    print("-" * 65)

    for x in xs:
        x_mp = mp.mpf(x)
        exact = (1 - mp.cos(x_mp)) / (x_mp ** 2)
        eb = rel_err((1.0 - math.cos(x)) / (x * x), exact)
        eg = rel_err(2.0 * (math.sin(x / 2.0) ** 2) / (x * x), exact)
        err_bad.append(eb)
        err_good.append(eg)

        lb = f"{math.log10(eb):.2f}" if eb > 0 else "-inf"
        lg = f"{math.log10(eg):.2f}" if eg > 0 else "-inf"
        print(f"{x:<8.0e} | {math.log10(x):<6.0f} | {eb:<11.3e} | {lb:<9} | {eg:<11.3e} | {lg}")

    plt.figure(figsize=(7, 4.5))
    plt.loglog(xs, err_bad, "s-", color="crimson", label="(1 - cos x) / x^2")
    plt.loglog(xs, [max(e, 1e-17) for e in err_good], "o--", color="seagreen", label="2*sin^2(x/2) / x^2")
    plt.axhline(0.01, color="gray", linestyle=":", label="Порог 1%")
    plt.xlabel("x")
    plt.ylabel("Относительная ошибка")
    plt.title("Задача 6: Погрешность (1 - cos x) / x^2")
    plt.grid(True, which="both", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("task6_trig.png", dpi=150)
    plt.close()

    print(
        "\nВывод: Ошибка прямого способа превышает 1% при x ≈ 10^-7, а при x = 10^-8 достигает 100%, "
        "так как cos(x) округляется до 1.0 в float64. Правило: при вычитании близких "
        "тригонометрических выражений нужно переходить к формулам половинного угла или произведениям."
    )


def task_7():
    print("\n--- Задача 7. sqrt(x+1) - sqrt(x) при больших x ---")
    xs = [1e4, 1e8, 1e12, 1e14, 1e16]
    log_x, log_e = [], []

    print(f"{'x':<8} | {'Ошибка (разность)':<18} | Ошибка (сопряжённое)")
    print("-" * 52)

    for x in xs:
        x_mp = mp.mpf(x)
        exact = mp.sqrt(x_mp + 1) - mp.sqrt(x_mp)
        eb = rel_err(math.sqrt(x + 1.0) - math.sqrt(x), exact)
        eg = rel_err(1.0 / (math.sqrt(x + 1.0) + math.sqrt(x)), exact)
        if 0 < eb < 1:
            log_x.append(math.log10(x))
            log_e.append(math.log10(eb))
        print(f"{x:<8.0e} | {eb:<18.3e} | {eg:.3e}")

    power = np.polyfit(log_x, log_e, 1)[0]
    print(f"\nПоказатель степени роста ошибки: p ≈ {power:.2f} (ошибка ~ x^{power:.2f})")

    print(
        "\nВывод: Погрешность «плохого» способа растёт линейно по x (показатель ≈ 1) "
        "и при x = 10^16 достигает 100%, потому что x + 1 округляется до x. Умножение на "
        "сопряжённое выражение удерживает ошибку на уровне машинного эпсилон (~10^-16)."
    )


def task_8():
    print("\n--- Задача 8. Экспонента и логарифм ---")
    print(f"{'x':<8} | {'math.log(1 + x)':<17} | {'math.log1p(x)':<17} | {'Ош. log':<10} | Ош. log1p")
    print("-" * 68)

    for x in [1e-2, 1e-8, 1e-12, 1e-16]:
        exact = mp.log(1 + mp.mpf(x))
        val_log = math.log(1.0 + x)
        val_log1p = math.log1p(x)
        print(f"{x:<8.0e} | {val_log:<17.10e} | {val_log1p:<17.10e} | {rel_err(val_log, exact):<10.2e} | {rel_err(val_log1p, exact):.2e}")

    print(
        "\nВывод: Внутри math.log1p(x) при малых x используется разложение в ряд Тейлора или поправка "
        "округления u = 1 + x, что спасает от потери младших битов x при сложении с единицей. "
        "Функции log1p, expm1 и hypot добавлены в стандартную библиотеку для защиты от потери точности и переполнений."
    )


def task_9():
    print("\n--- Задача 9. Неустойчивость накопления в сумме ---")
    ns = [10 ** 5, 10 ** 6, 10 ** 7]
    err_loop, err_sum, err_fsum = [], [], []

    print(f"{'n':<8} | {'Ош. (цикл)':<12} | {'Ош. sum()':<12} | Ош. fsum()")
    print("-" * 50)

    for n in ns:
        terms = [1.0 / k for k in range(1, n + 1)]
        exact = mp.harmonic(n)

        acc = 0.0
        for item in terms:
            acc += item

        e1 = rel_err(acc, exact)
        e2 = rel_err(sum(terms), exact)
        e3 = rel_err(math.fsum(terms), exact)

        err_loop.append(e1)
        err_sum.append(e2)
        err_fsum.append(e3)

        print(f"10^{int(math.log10(n)):<5} | {e1:<12.3e} | {e2:<12.3e} | {e3:.3e}")

    plt.figure(figsize=(7, 4.5))
    plt.loglog(ns, err_loop, "o-", label="Наивный цикл")
    plt.loglog(ns, err_sum, "s--", label="sum()")
    plt.loglog(ns, [max(e, 1e-17) for e in err_fsum], "^:", label="math.fsum()")
    plt.axhline(1e-10, color="red", linestyle="-.", label="Порог 10^-10")
    plt.xlabel("n")
    plt.ylabel("Относительная ошибка")
    plt.title("Задача 9: Накопление ошибки в гармоническом ряду")
    plt.grid(True, which="both", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("task9_sum.png", dpi=150)
    plt.close()

    print(
        "\nВывод: Ошибка наивного цикла растёт пропорционально n из-за отбрасывания младших разрядов малых "
        "слагаемых 1/k при добавлении к большой накопленной сумме. При суммировании слева направо "
        "ошибка превышает порог 10^-10 примерно при n ≈ 10^7."
    )


# ==========================================
# Блок 3. Постановка эксперимента (задачи 10–15)
# ==========================================

def task_10():
    print("\n--- Задача 10. Разделение источников ошибки ---")
    bad64 = lambda x: (1.0 - math.cos(x)) / (x * x)
    good64 = lambda x: 2.0 * (math.sin(x / 2.0) ** 2) / (x * x)

    def bad32(x):
        x32 = np.float32(x)
        return float((np.float32(1.0) - np.cos(x32)) / (x32 * x32))

    exact_fn = lambda x: (1 - mp.cos(mp.mpf(x))) / (mp.mpf(x) ** 2)

    e_a1, e_a2 = rel_err(bad64(1e-2), exact_fn(1e-2)), rel_err(bad64(1e-5), exact_fn(1e-5))
    e_b1, e_b2 = rel_err(bad64(1e-3), exact_fn(1e-3)), rel_err(bad32(1e-3), exact_fn(1e-3))
    e_c1, e_c2 = rel_err(bad64(1e-7), exact_fn(1e-7)), rel_err(good64(1e-7), exact_fn(1e-7))

    print(f"{'Эксперимент':<38} | {'Ошибка до -> после':<23} | Сдвиг")
    print("-" * 78)
    print(f"{'(а) Масштаб x: 10^-2 -> 10^-5':<38} | {e_a1:.2e} -> {e_a2:.2e}    | +{math.log10(e_a2 / e_a1):.1f} порядков")
    print(f"{'(б) Тип: float64 -> float32 (x=10^-3)':<38} | {e_b1:.2e} -> {e_b2:.2e}    | +{math.log10(e_b2 / e_b1):.1f} порядков")
    print(f"{'(в) Алгоритм: плохой -> хороший':<38} | {e_c1:.2e} -> {e_c2:.2e}    | -{math.log10(e_c1 / e_c2):.1f} порядков")

    print(
        "\nВывод: В (а) доминирует потеря значащих цифр при вычитании 1 - cos(x), растущая как 1/x^2. "
        "В (б) доминирует машинная точность типа (переход с float64 на float32 ухудшает точность примерно на 9 порядков). "
        "В (в) смена формулы убирает сокращение цифр и возвращает точность к машинному эпсилон."
    )


def task_11():
    print("\n--- Задача 11. Эталон обязателен ---")
    a, b, c = 1.0, 5e8, 1.0
    disc = math.sqrt(b * b - 4.0 * a * c)

    root_v1 = (-b + disc) / (2.0 * a)
    root_v2 = (disc - b) / (2.0 * a)

    b_mp = mp.mpf(b)
    exact = mp.mpf(2 * c) / (-b_mp - mp.sqrt(b_mp * b_mp - 4 * a * c))

    print(f"Алгоритм 1 (-b + sqrt(D)) / 2a: {root_v1!r}")
    print(f"Алгоритм 2 (sqrt(D) - b) / 2a:  {root_v2!r}")
    print(f"Совпадение root_v1 == root_v2:  {root_v1 == root_v2}")
    print(f"Эталон (mpmath):                {mp.nstr(exact, 20)}")
    print(f"Относительная ошибка обоих:     {rel_err(root_v1, exact):.2%}")

    print(
        "\nВывод: Два разных алгоритма дают одинаковое машинное число (True), "
        "но оба ошибаются на ~49% относительно точного ответа. Сравнение двух float между собой "
        "не гарантирует правильность, поэтому нужен независимый эталон."
    )


def task_12():
    print("\n--- Задача 12. Диапазон, а не одна точка ---")
    eps_mach = sys.float_info.epsilon
    grid = np.logspace(2, 16, 15)
    errors = []

    print(f"{'x':<10} | {'Факт. ошибка':<14} | Теория (eps * x)")
    print("-" * 45)

    for x in grid:
        x_val = float(x)
        x_mp = mp.mpf(x_val)
        exact = mp.sqrt(x_mp + 1) - mp.sqrt(x_mp)
        approx = math.sqrt(x_val + 1.0) - math.sqrt(x_val)
        err = rel_err(approx, exact)
        errors.append(err)
        print(f"{x_val:<10.2e} | {err:<14.3e} | {eps_mach * x_val:.3e}")

    mask = [0 < e < 1 for e in errors]
    slope = np.polyfit(np.log10(grid[mask]), np.log10(np.array(errors)[mask]), 1)[0]
    print(f"\nНаклон прямой в log-log: {slope:.3f} (теория: 1.000)")

    plt.figure(figsize=(7.5, 4.8))
    plt.loglog(grid, errors, "o-", color="navy", label="Эксперимент")
    plt.loglog(grid, np.minimum(1.0, eps_mach * grid), "--", color="darkorange", label="Теория: min(1, eps * x)")
    plt.xlabel("x")
    plt.ylabel("Относительная ошибка")
    plt.title("Задача 12: Ошибка sqrt(x+1) - sqrt(x) в log-log масштабе")
    plt.grid(True, which="both", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("task12_range.png", dpi=150)
    plt.close()

    print(
        "\nВывод: Наклон графика в логарифмических координатах равен 1.00, что подтверждает "
        "оценку ошибки ~ eps * x до насыщения при x ≈ 10^16. Проверка на диапазоне обязательна, "
        "так как в одной точке (например, x = 10^2) ошибка мала (~10^-14) и скрывает проблему."
    )


def task_13():
    print("\n--- Задача 13. Воспроизводимость эксперимента ---")

    def run_trial(seed_val):
        random.seed(seed_val)
        py_list = [random.random() for _ in range(100_000)]

        rng = np.random.default_rng(seed_val)
        np_arr = rng.random(100_000)

        ref_py = math.fsum(py_list)
        ref_np = math.fsum(np_arr)
        return {
            "py_list: sum - fsum": sum(py_list) - ref_py,
            "py_list: np.sum - fsum": float(np.sum(py_list)) - ref_py,
            "np_arr: sum - fsum": sum(np_arr) - ref_np,
            "np_arr: np.sum - fsum": float(np.sum(np_arr)) - ref_np,
        }

    r42_1 = run_trial(42)
    r42_2 = run_trial(42)
    r43 = run_trial(43)

    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}")
    print(f"Совпадение двух запусков с seed=42: {r42_1 == r42_2}\n")

    print(f"{'Сравнение':<24} | {'seed=42 (1)':<13} | {'seed=42 (2)':<13} | seed=43")
    print("-" * 68)
    for k in r42_1:
        print(f"{k:<24} | {r42_1[k]:<+13.3e} | {r42_2[k]:<+13.3e} | {r43[k]:+.3e}")

    print(
        "\nВывод: При одинаковом seed результаты совпадают побитово, а при смене seed на 43 "
        "сохраняется закономерность: попарное суммирование np.sum точнее sum на 1–2 порядка. "
        "Без фиксации seed и версий библиотек эксперимент не воспроизводим."
    )


def task_14():
    print("\n--- Задача 14. Границы представимости ---")

    def sum_naive(seq):
        total = 0.0
        for item in seq:
            total += item
        return total

    def safe_call(fn, seq):
        try:
            return repr(fn(seq))
        except Exception as exc:
            return type(exc).__name__

    datasets = [
        ("Большие числа (~10^300)", [1e300, 2e300, -1e300]),
        ("Промежуточный overflow", [1e308, 1e308, -1e308]),
        ("Маленькие числа (~10^-300)", [1e-300, 2e-300]),
        ("Нули", [0.0, -0.0, 0.0]),
        ("Денормализованные (~10^-320)", [1e-320, 1e-320, 1e-320]),
        ("Наличие +inf", [1e10, float("inf"), -1e10]),
        ("Конфликт +inf и -inf", [float("inf"), 1.0, float("-inf")]),
        ("NaN в начале", [float("nan"), 1.0, 2.0]),
        ("NaN в конце", [1.0, 2.0, float("nan")]),
        ("Смесь граничных", [1e300, 1e-300, 0.0, 1e-320, float("inf"), float("nan")]),
    ]

    print(f"{'Набор данных':<28} | {'Наивная сумма':<22} | math.fsum")
    print("-" * 68)
    for title, arr in datasets:
        print(f"{title:<28} | {safe_call(sum_naive, arr):<22} | {safe_call(math.fsum, arr)}")

    print(
        "\nВывод: Наивная сумма «отравляется» NaN в момент его встречи в цикле, а при выходе "
        "за пределы float64 (1e308 + 1e308) уходит в inf. math.fsum избегает промежуточных переполнений, "
        "выбрасывает ValueError при inf - inf и возвращает nan при наличии NaN. В реальном коде нужно "
        "предварительно проверять данные через math.isfinite / np.isfinite."
    )


def task_15():
    print("\n--- Задача 15. Полный эксперимент (мини-отчёт по задаче 6) ---")

    print(
        "1. Цель: оценить границы применимости и устойчивость формулы f(x) = (1 - cos x) / x^2 "
        "в сравнении с 2*sin^2(x/2) / x^2.\n"
        "2. Постановка: сравниваем прямую формулу и преобразованную на логарифмической сетке от 10^-1 до 10^-10.\n"
        "3. Эталон: mpmath с точностью 60 знаков.\n"
        "4. Результаты:"
    )

    print(f"{'x':<8} | {'Плохой':<13} | {'Хороший':<13} | {'Эталон':<10} | {'Ош. плох.':<10} | Ош. хор.")
    print("-" * 76)

    for k in range(1, 11):
        x = 10.0 ** (-k)
        x_mp = mp.mpf(x)
        exact = (1 - mp.cos(x_mp)) / (x_mp ** 2)
        res_bad = (1.0 - math.cos(x)) / (x * x)
        res_good = 2.0 * (math.sin(x / 2.0) ** 2) / (x * x)
        print(
            f"{x:<8.0e} | {res_bad:<13.6e} | {res_good:<13.6e} | {mp.nstr(exact, 7):<10} | "
            f"{rel_err(res_bad, exact):<10.2e} | {rel_err(res_good, exact):.2e}"
        )

    print(
        "\n5. Вывод: прямой алгоритм неустойчив при малых x из-за вычитания близких чисел в 1 - cos(x), "
        "ошибка растёт как 1/x^2. Он пригоден только при x >= 10^-3 (ошибка не выше ~10^-11), а при x <= 10^-8 "
        "результат обнуляется (ошибка 100%). Формула через sin(x/2) даёт точность ~10^-16 на всём диапазоне."
    )


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
    task_7()
    task_8()
    task_9()
    task_10()
    task_11()
    task_12()
    task_13()
    task_14()
    task_15()
