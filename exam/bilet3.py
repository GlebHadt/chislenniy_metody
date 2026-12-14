import math


def f(x):
    return x**2 - 2


def secant_method(x_first, x_second, num_steps):
    print("Шаг |       x_k      |    f(x_k)   | f(x_k) - f(x_k-1)")
    p0, p1 = x_first, x_second
    for i in range(1, num_steps + 1):
        delta_f = f(p1) - f(p0)
        p_next = p1 - f(p1) * (p1 - p0) / delta_f
        p0, p1 = p1, p_next
        print(f" {i:<2} | {p1:14.8f} | {f(p1):11.6f} | {delta_f:15.6f}")
    return p1


ref_root = math.sqrt(2)
for start_a, start_b in [(1, 2), (1, 1.001)]:
    print(
        f"Начальные точки: x0 = {start_a}, x1 = {start_b} | Знаменатель ="
        f" {f(start_b) - f(start_a):.6f}"
    )
    res = secant_method(start_a, start_b, 2)
    rel_err = abs(res - ref_root) / ref_root
    print(f"Итог x = {res:.8f} | Относительная погрешность = {rel_err:.2e}\n")

print("--- Сходимость при близких точках x0 = 1, x1 = 1.001 (8 шагов) ---")
secant_method(1, 1.001, 8)


def f_approx(x):
    return round(f(x), 3)


print("\n--- Эффект округления до 3 знаков при x0 = 1, x1 = 1.001 ---")
a, b = 1, 1.001
print(
    f"Разность f(x1)-f(x0) точная = {f(b) - f(a):.6f}, округленная ="
    f" {f_approx(b) - f_approx(a):.6f}"
)
x2_rnd = b - f_approx(b) * (b - a) / (f_approx(b) - f_approx(a))
x2_exact = b - f(b) * (b - a) / (f(b) - f(a))
print(f"x2 с округлением = {x2_rnd:.6f} | x2 без округления = {x2_exact:.6f}")

