import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Создаёт таблицу формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns, dtype=int).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    """Возвращает прямоугольный фрагмент матрицы обычным срезом."""
    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    """В независимой копии заменяет прямоугольный срез одним значением."""
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Умножает матрицу на вектор через оператор @."""
    mat = np.asarray(matrix, dtype=float)
    vec = np.asarray(vector, dtype=float)
    return (mat @ vec).tolist()


def matrix_multiply(
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    """Матричное произведение left @ right как обычный список списков."""
    left_arr = np.asarray(left, dtype=float)
    right_arr = np.asarray(right, dtype=float)
    return (left_arr @ right_arr).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонирует матрицу: строки становятся столбцами."""
    return np.asarray(matrix, dtype=float).T.tolist()


def solve_system(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Решает квадратную систему matrix @ x = vector."""
    mat = np.asarray(matrix, dtype=float)
    vec = np.asarray(vector, dtype=float)
    solution = np.linalg.solve(mat, vec)
    return np.round(solution, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Усредняет последнюю ось тензора: например RGB-каналы изображения."""
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками-векторами."""
    p1 = np.asarray(first, dtype=float)
    p2 = np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(p2 - p1)), 6)