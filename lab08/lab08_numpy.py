import numpy as np


# Задание 1. Создание векторов и матриц

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)


# Задание 2. Индексы и срезы в векторе

print("\nЗадание 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])


# Задание 3. Строки и столбцы таблицы

temperatures = np.array([,
 ,
    [10, 12, 15, 18]
])

print("\nЗадание 3")
print("Форма массива:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Количество элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:")
print(temperatures[:2, 1:])
print("Центральный фрагмент:")
print(temperatures[0:2, 1:3])


# Задание 4. Прямоугольные срезы

matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗадание 4")
part1 = matrix[:3, :]
print("Первые три строки:\n", part1)
print("shape:", part1.shape)

part2 = matrix[3:, :]
print("Последние две строки:\n", part2)
print("shape:", part2.shape)

part3 = matrix[:, :2]
print("Первые два столбца:\n", part3)
print("shape:", part3.shape)

part4 = matrix[1:4, 2:5]
print("Фрагмент строк 1-3 и столбцов 2-4:\n", part4)
print("shape:", part4.shape)

part5 = matrix[3:5, 3:5]
print("Правый нижний блок 2x2:\n", part5)
print("shape:", part5.shape)


# Задание 5. Изменение массива с помощью срезов

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1, 1] = 9

# Метод .copy() нужен для создания независимой копии массива в памяти.
# Простое присваивание (changed_hours = hours) создало бы ссылку на тот же объект,
# и изменения через срезы испортили бы исходный массив hours.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

print("\nЗадание 5")
print("Измененный массив changed_hours:", changed_hours)
print("Исходный массив hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("Измененная матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)


# Задание 6. Изменение формы

numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T

# reshape(3, 4) работает, так как общее число элементов совпадает: 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку ValueError, потому что для таблицы 5x3 нужно 15 элементов,
# а в массиве numbers их только 12.
print("\nЗадание 6")
print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)