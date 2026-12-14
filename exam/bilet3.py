import math

def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)

    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k,
            "x_prev": x_prev,
            "x_curr": x_curr,
            "f_curr": f_curr,
            "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"

def print_journal_secant(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(
            f"{row['iter']:>3} | {row['x_prev']:>14.10f} | {row['x_curr']:>14.10f} | "
            f"{row['f_curr']:>14.3e} | {row['step']:>10.2e}"
        )

# === Решение задач Билета 3 ===
def f(x):
    return x**2 - 2

exact = math.sqrt(2)

# 1. Пара x0 = 1, x1 = 2 (ровно 2 итерации, поэтому ставим eps=0 и max_iter=2)
root1, j1, status1 = secant(f, x0=1.0, x1=2.0, eps=0, max_iter=2)
print_journal_secant(j1, "Билет 3 (пункт 1): x0 = 1, x1 = 2 (2 итерации)")
rel_err1 = abs(root1 - exact) / exact
print(f"Результат x = {root1:.10f}, отн. погрешность = {rel_err1:.2e}")

# 2. Пара x0 = 1, x1 = 1.001 (ровно 2 итерации)
root2, j2, status2 = secant(f, x0=1.0, x1=1.001, eps=0, max_iter=2)
print_journal_secant(j2, "Билет 3 (пункт 2): x0 = 1, x1 = 1.001 (2 итерации)")
rel_err2 = abs(root2 - exact) / exact
print(f"Результат x = {root2:.10f}, отн. погрешность = {rel_err2:.2e}")

# 3. Дополнительно: сколько всего итераций нужно при (1, 1.001) до точности 1e-12
root3, j3, status3 = secant(f, x0=1.0, x1=1.001, eps=1e-12, max_iter=100)
print(f"\nДо полной сходимости при (1, 1.001): корень = {root3:.12f}, итераций = {len(j3)}, статус = {status3}")
