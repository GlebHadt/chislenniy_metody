import numpy as np
from decimal import Decimal

print("NumPy version:", np.__version__)


# Задача 1
print('=' * 40)
print('Задача 1')
print('=' * 40)
a = np.arange(60).reshape(3, 4, 5)
print("shape:", a.shape)
print("ndim:", a.ndim)
print("size:", a.size)
print("dtype:", a.dtype)
print("strides:", a.strides)
print("C_CONTIGUOUS:", a.flags["C_CONTIGUOUS"])
print("Вывод: strides показывает шаг в байтах при переходе на один элемент по каждой оси. Для int64 (8 байт) и формы (3, 4, 5) получаем (160, 40, 8): 8 байт до соседнего элемента, 5*8=40 до следующей строки и 4*5*8=160 до следующего блока. size равен 60, потому что всего в массиве 3*4*5 элементов.")


# Задача 2
print('=' * 40)
print('Задача 2')
print('=' * 40)
a = np.array([1, 2, 3, 4])
print("a:", a, "dtype:", a.dtype)
print("a / 2:", a / 2)
print("a // 2:", a // 2)
print("a / 2.0:", a / 2.0)
print("(a / 2).dtype:", (a / 2).dtype)
print("(a // 2).dtype:", (a // 2).dtype)
print("a после операций:", a)

b = np.array([1, 2, 3], dtype=np.int8)
result = b + np.int8(127)
print("b:", b, "dtype:", b.dtype)
print("b + 127:", result, "dtype:", result.dtype)
print("Без переполнения:", b.astype(np.int16) + 127)
print("Вывод: обычное деление / создаёт новый массив float64 и не меняет исходный a, а // делает целочисленное деление. В int8 помещаются числа только от -128 до 127, поэтому при прибавлении 127 происходит переполнение и числа уходят в минус. NumPy не падает с ошибкой при переполнении целых чисел, поэтому для больших сумм тип нужно расширить заранее.")


# Задача 3
print('=' * 40)
print('Задача 3')
print('=' * 40)
e32_requested = float(np.float32(0.1)) - 0.1
e64_requested = float(np.float64(0.1)) - 0.1
print("float32 requested repr:", repr(e32_requested))
print("float32 requested .20e:", f"{e32_requested:.20e}")
print("float64 requested repr:", repr(e64_requested))
print("float64 requested .20e:", f"{e64_requested:.20e}")

exact = Decimal("0.1")
err32 = abs(Decimal(float(np.float32(0.1))) - exact)
err64 = abs(Decimal(float(np.float64(0.1))) - exact)
print("Абсолютная ошибка float32 относительно точного 0.1:", err32)
print("Абсолютная ошибка float64 относительно точного 0.1:", err64)
print("Отношение ошибок float32 / float64:", float(err32 / err64))
print("Вывод: float32 хранит меньше битов, поэтому представление 0.1 у него менее точное, чем у float64. При вычитании обычного float 0.1 ошибка float64 обнуляется, так как Python float сам является 64-битным, поэтому для честного сравнения берём точный Decimal('0.1'). float32 подходит для нейросетей и графики, а float64 нужен там, где критична точность расчётов.")


# Задача 4
print('=' * 40)
print('Задача 4')
print('=' * 40)
arrays = {
    "zeros float64": np.zeros((2, 3), dtype=np.float64),
    "zeros float32": np.zeros((2, 3), dtype=np.float32),
    "ones int16": np.ones((2, 3), dtype=np.int16),
    "full uint8": np.full((2, 3), 7, dtype=np.uint8),
}
for name, arr in arrays.items():
    print(name, "dtype:", arr.dtype, "nbytes:", arr.nbytes)

bytes64 = 1000 * 1000 * np.dtype(np.float64).itemsize
bytes32 = 1000 * 1000 * np.dtype(np.float32).itemsize
print("float64 для (1000,1000):", bytes64, "байт")
print("float32 для (1000,1000):", bytes32, "байт")
print("Экономия float32:", bytes64 - bytes32, "байт")
print("Вывод: float32 занимает вдвое меньше памяти, чем float64, и экономит 4 МБ на массиве 1000x1000. При этом точность у float32 ниже, поэтому выбор типа зависит от того, что важнее в задаче: экономия памяти или высокая точность.")


# Задача 5
print('=' * 40)
print('Задача 5')
print('=' * 40)
a = np.arange(24)
current = a
for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    current = current.reshape(shape)
    print("shape:", current.shape, "данные сохранены:", np.array_equal(a, current.ravel()))
print("Вывод: reshape обычно возвращает view и просто меняет shape и strides без копирования данных в памяти. Копия создаётся только тогда, когда элементы в памяти лежат не подряд (например, после транспонирования) и новую форму нельзя задать одними strides.")


# Задача 6
print('=' * 40)
print('Задача 6')
print('=' * 40)
M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()
print("f.base is None:", f.base is None)
print("r.base is M:", r.base is M)
f[0] = 999
print("После f[0] = 999, M:\n", M)
r[1] = 888
print("После r[1] = 888, M:\n", M)
print("Вывод: flatten всегда делает копию массива, поэтому изменение f не затрагивает исходную матрицу M. ravel старается вернуть view на ту же память, из-за чего правки в r меняют M. Когда нужна независимая копия, берём flatten, а для экономии памяти при чтении — ravel.")


# Задача 7
print('=' * 40)
print('Задача 7')
print('=' * 40)
v = np.arange(5)
col = v[:, None]
row = v[None, :]
squeezed = np.squeeze(col)
transposed = np.arange(6).reshape(2, 3).T
print("v[:, None]:", col.shape, "\n", col)
print("v[None, :]:", row.shape, "\n", row)
print("squeeze:", squeezed.shape, squeezed)
print("reshape(2,3).T:", transposed.shape, "\n", transposed)
print("v[:, None] + v[None, :]:\n", col + row)
print("Вывод: None (newaxis) добавляет ось длины 1, превращая вектор в столбец (5,1) или строку (1,5), а squeeze убирает оси длины 1 обратно. .T меняет строки и столбцы местами. При сложении столбца и строки через broadcasting получается матрица (5,5) — таблица сумм v[i] + v[j] (а с умножением вышла бы таблица умножения).")


# Задача 8
print('=' * 40)
print('Задача 8')
print('=' * 40)
A = np.arange(6).reshape(2, 3)
B = A.T
print("A:\n", A)
print("B=A.T:\n", B)
print("B.base is A:", B.base is A)
B[0, 1] = 999
print("После B[0,1]=999, A:\n", A)
print("A.strides:", A.strides, "B.strides:", B.strides)
print("Вывод: транспонирование .T возвращает view, а не копию данных. В памяти числа остаются на своих местах, просто меняются местами значения strides с (24, 8) на (8, 24). Поэтому изменение элемента в B меняет и исходный массив A.")


# Задача 9
print('=' * 40)
print('Задача 9')
print('=' * 40)
A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)
AB = A @ B
ATBT = A.T @ B.T
AA = A * A
print("A.shape:", A.shape, "\n", A)
print("B.shape:", B.shape, "\n", B)
print("A @ B:", AB.shape, "\n", AB)
print("A.T @ B.T:", ATBT.shape, "\n", ATBT)
print("A * A:", AA.shape, "\n", AA)
try:
    print("A * B:", A * B)
except ValueError as e:
    print("A * B вызывает ValueError:", e)

D = np.diag([2, 3])
print("Диагональная D:\n", D)
print("D * D:\n", D * D)
print("D @ D:\n", D @ D)
print("Вывод: оператор * умножает массивы поэлементно и требует одинаковых форм, поэтому A * B падает с ошибкой. Оператор @ выполняет матричное умножение по правилам линейной алгебры. На диагональной матрице D оба оператора дают одинаковый результат, так как вне диагонали стоят нули.")


# Задача 10
print('=' * 40)
print('Задача 10')
print('=' * 40)
M = np.arange(12).reshape(3, 4)
print("M:\n", M)
print("sum(axis=0):", M.sum(axis=0))
print("sum(axis=1):", M.sum(axis=1))
print("mean(axis=0):", M.mean(axis=0))
print("mean(axis=1):", M.mean(axis=1))
print("argmax(axis=0):", M.argmax(axis=0))
print("argmax(axis=1):", M.argmax(axis=1))
print("Проверка суммы по столбцам вручную:", [0+4+8, 1+5+9, 2+6+10, 3+7+11])
print("Вывод: axis=0 сворачивает строки, поэтому sum, mean и argmax считаются отдельно для каждого столбца. axis=1 сворачивает столбцы и даёт результат по каждой строке. Ручной подсчёт подтверждает, что sum(axis=0) складывает элементы именно по столбцам.")


# Задача 11
print('=' * 40)
print('Задача 11')
print('=' * 40)
X = np.random.default_rng(42).normal(size=(5, 3))
mean0 = X.mean(axis=0)
mean0_keep = X.mean(axis=0, keepdims=True)
print("X:\n", X)
print("mean(axis=0):", mean0, "shape:", mean0.shape)
print("mean(axis=0, keepdims=True):", mean0_keep, "shape:", mean0_keep.shape)
centered1 = X - mean0
centered2 = X - mean0_keep
print("Формы после вычитания:", centered1.shape, centered2.shape)
print("std(axis=1):", X.std(axis=1), "shape:", X.std(axis=1).shape)
print("std(axis=1, keepdims=True):", X.std(axis=1, keepdims=True), "shape:", X.std(axis=1, keepdims=True).shape)
normalized = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)
print("Нормированные строки:\n", normalized)
print("Средние по строкам:", normalized.mean(axis=1))
print("Std по строкам:", normalized.std(axis=1))
print("Вывод: keepdims сохраняет свернутую ось с длиной 1, давая форму (1,3) или (5,1) вместо одномерного массива. Без keepdims вычитание среднего по строкам из матрицы (5,3) вызвало бы ошибку форм при broadcasting. С keepdims=True оси согласуются без лишних преобразований.")


# Задача 12
print('=' * 40)
print('Задача 12')
print('=' * 40)
a = np.arange(10)
b = a[2:5]
b[0] = 999
print("После изменения view b, a:", a)
c = a[2:5].copy()
c[0] = 555
print("После изменения копии c, a:", a)
print("c:", c)
print("Вывод: обычный срез возвращает view, поэтому изменение b[0] сразу меняет исходный массив a. В численных экспериментах это может незаметно испортить исходные данные, если делать преобразования над срезом без .copy(). View хорош для экономии памяти при чтении, а для независимых правок нужна копия.")


# Задача 13
print('=' * 40)
print('Задача 13')
print('=' * 40)
a = np.random.default_rng(0).normal(size=20)
print("Исходный массив:", a)
print("Положительных элементов:", a[a > 0].size)
print("Элементов между -1 и 1:", a[(a > -1) & (a < 1)].size)
print("Выборка по индексам [0,5,10,15]:", a[[0, 5, 10, 15]])
print("Выбросы |a| > 2:", a[np.abs(a) > 2])
a[a < 0] = 0
print("После зануления отрицательных:", a)
try:
    bad = a[a > 0] & (a < 1)
    print("Ошибочная запись сработала:", bad)
except TypeError as e:
    print("a[a > 0] & (a < 1) — ошибка:", e)

print("Правильная выборка a[(a > 0) & (a < 1)]:", a[(a > 0) & (a < 1)])
print("Вывод: сначала нужно объединить две булевы маски через & в круглых скобках, а уже потом передавать результат в квадратные скобки. В ошибочной записи a[a > 0] сначала возвращает числа float64, и оператор & пытается сделать побитовое И между числами и булевой маской.")


# Задача 14
print('=' * 40)
print('Задача 14')
print('=' * 40)
X = np.random.default_rng(1).normal(size=(100, 3))
mu = X.mean(axis=0)
sigma = X.std(axis=0)
X_norm = (X - mu) / sigma
print("Средние нормированных столбцов:", X_norm.mean(axis=0))
print("Std нормированных столбцов:", X_norm.std(axis=0))

D = np.linalg.norm(X_norm[:, None, :] - X_norm[None, :, :], axis=2)
print("D.shape:", D.shape)
print("Диагональ близка к нулю:", np.allclose(np.diag(D), 0))
print("Матрица симметрична:", np.allclose(D, D.T))
print("Фрагмент матрицы расстояний (первые 5x5):\n", D[:5, :5])
print("Вывод: broadcasting позволяет вычесть каждый вектор наблюдения из каждого другого без циклов, получив тензор разностей (100,100,3). Норма по оси признаков даёт симметричную матрицу расстояний (100,100) с нулевой диагональю.")


# Задача 15
print('=' * 40)
print('Задача 15')
print('=' * 40)
rng = np.random.default_rng(42)
raw = rng.normal(loc=20, scale=2, size=(30, 4))
raw[7, 2] = 100

print("1) shape:", raw.shape, "dtype:", raw.dtype, "size:", raw.size)

means = raw.mean(axis=0)
stds = raw.std(axis=0)
outliers = np.abs(raw - means) > 3 * stds
print("2) Число найденных выбросов:", np.count_nonzero(outliers))
print("Маска выбросов (первые 10 строк):\n", outliers[:10])

raw_nan = raw.copy()
raw_nan[outliers] = np.nan
col_means = np.nanmean(raw_nan, axis=0)
cleaned = np.where(np.isnan(raw_nan), col_means, raw_nan)
print("3) Средние без выбросов:", col_means)
print("Массив после замены NaN средними (первые 10 строк):\n", cleaned[:10])

transposed = cleaned.T
restored = transposed.T
print("4) После .T форма:", transposed.shape)
print("Обратное транспонирование восстановило данные:", np.array_equal(cleaned, restored))

flat = cleaned.ravel()
reshaped = flat.reshape(30, 4)
print("5) ravel shape:", flat.shape)
print("Восстановление reshape верно:", np.array_equal(cleaned, reshaped))

sensor_mean = cleaned.mean(axis=0)
sensor_std = cleaned.std(axis=0)
print("6) Средние по датчикам:", sensor_mean)
print("Std по датчикам:", sensor_std)

normalized = (cleaned - sensor_mean) / sensor_std
print("7) Средние нормированных столбцов:", normalized.mean(axis=0))
print("Std нормированных столбцов:", normalized.std(axis=0))

print("Вывод: copy() понадобился перед заменой выбросов на NaN, чтобы не испортить исходный массив raw. Broadcasting сработал при поиске выбросов, подстановке средних через np.where и нормировке столбцов. Ошибка формы могла бы возникнуть, если бы средние считались по axis=1 вместо axis=0 и вычитались без keepdims.")
