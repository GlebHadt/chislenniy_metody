import numpy as np

raw_A = "1 2 3 4; 2 3 4 1; 3 4 1 2; 4 1 2 3"
raw_b = "30 25 24 27"

matrix_A = np.array([list(map(float, row.split())) for row in raw_A.split(";")])
vector_b = np.array(list(map(float, raw_b.split())))


def show_augmented_matrix(mat, rhs):
    augmented = np.hstack((mat, rhs.reshape(-1, 1)))
    for line in augmented:
        formatted_line = "  ".join(f"{val:10.4f}" for val in line)
        print(formatted_line)
    print()


def solve_upper_triangular(upper_mat, rhs):
    size = len(rhs)
    solution = np.zeros(size, dtype=float)

    for row_idx in reversed(range(size)):
        known_sum = 0.0
        for col_idx in range(row_idx + 1, size):
            known_sum += upper_mat[row_idx, col_idx] * solution[col_idx]
        solution[row_idx] = (rhs[row_idx] - known_sum) / upper_mat[row_idx, row_idx]

    return solution


def gaussian_elimination(mat, rhs, use_pivoting=False):
    U = np.array(mat, dtype=float, copy=True)
    c = np.array(rhs, dtype=float, copy=True)
    size = len(c)
    row_swaps = 0

    print()
    if use_pivoting:
        print("МЕТОД ГАУССА С ВЫБОРОМ ГЛАВНОГО ЭЛЕМЕНТА")
    else:
        print("МЕТОД ГАУССА БЕЗ ВЫБОРА ГЛАВНОГО ЭЛЕМЕНТА")

    print()
    print("Исходная матрица:")
    show_augmented_matrix(U, c)

    for step in range(size - 1):
        if use_pivoting:
            sub_col = np.abs(U[step:, step])
            best_row = step + int(np.argmax(sub_col))

            if best_row != step:
                U[[step, best_row]] = U[[best_row, step]]
                c[[step, best_row]] = c[[best_row, step]]
                row_swaps += 1

                print(f"Перестановка строк {step + 1} и {best_row + 1}")
                show_augmented_matrix(U, c)

        pivot_val = U[step, step]
        print(f"Шаг {step + 1}")
        print(f"Ведущий элемент: {pivot_val:.6f}")

        if abs(pivot_val) < 1e-12:
            raise ValueError("Нулевой ведущий элемент")

        for target_row in range(step + 1, size):
            multiplier = U[target_row, step] / pivot_val
            U[target_row, step:] = U[target_row, step:] - multiplier * U[step, step:]
            c[target_row] = c[target_row] - multiplier * c[step]

        show_augmented_matrix(U, c)

    if abs(U[size - 1, size - 1]) < 1e-12:
        raise ValueError("Нулевой ведущий элемент")

    result = solve_upper_triangular(U, c)

    print("Решение:")
    for idx, val in enumerate(result):
        print(f"x{idx + 1} = {val:.10f}")

    print(f"Количество перестановок: {row_swaps}")

    print("Диагональные элементы:")
    print(np.diag(U))

    return result, row_swaps


print("ИСХОДНАЯ РАСШИРЕННАЯ МАТРИЦА [A | b]")
show_augmented_matrix(matrix_A, vector_b)

sol_no_pivot, swaps_no_pivot = gaussian_elimination(matrix_A, vector_b, use_pivoting=False)
sol_pivot, swaps_pivot = gaussian_elimination(matrix_A, vector_b, use_pivoting=True)

sol_ref = np.linalg.solve(matrix_A, vector_b)

print()
print("СРАВНЕНИЕ С NUMPY")
print("Без выбора:", sol_no_pivot)
print("С выбором:", sol_pivot)
print("NumPy:", sol_ref)

print("Без выбора совпадает с NumPy:", np.allclose(sol_no_pivot, sol_ref))
print("С выбором совпадает с NumPy:", np.allclose(sol_pivot, sol_ref))

print()
print("ПРОВЕРКА ПОДСТАНОВКОЙ")
for idx in range(len(vector_b)):
    lhs_val = np.sum(matrix_A[idx] * sol_no_pivot)
    print(f"Уравнение {idx + 1}: {lhs_val:.10f} = {vector_b[idx]:.10f}")

print()
print("ПОГРЕШНОСТЬ")
err_no_pivot = np.linalg.norm(np.dot(matrix_A, sol_no_pivot) - vector_b)
err_pivot = np.linalg.norm(np.dot(matrix_A, sol_pivot) - vector_b)
print("Без выбора:", err_no_pivot)
print("С выбором:", err_pivot)

print()
print("ИТОГОВОЕ СРАВНЕНИЕ")
print("Перестановки без выбора:", swaps_no_pivot)
print("Перестановки с выбором:", swaps_pivot)

print()
print("ИТОГОВОЕ РЕШЕНИЕ")
for idx, val in enumerate(sol_ref):
    print(f"x{idx + 1} = {val:.6f}")
