import numpy as np

print("=== Часть 1.1: Арифметические операции с целыми числами ===")
# 1. Создание массивов и базовые операции
mas1 = np.array([34, 45, 56, 0, -1])
mas2 = np.array([5, 3, 2, 10, -5])

print("mas1 =", mas1)
print("mas2 =", mas2)
print("Сложение:", mas1 + mas2)
print("Вычитание:", mas1 - mas2)
print("Умножение:", mas1 * mas2)
print("Деление:", mas1 / mas2)
print("Целочисленное деление:", mas1 // mas2)
print("Остаток от деления:", mas1 % mas2)
print("Возведение в степень:", mas1 ** 2)

print("\n=== Часть 1.2: Разные типы данных ===")
# 2. Операции с разными типами данных
int_arr = np.array([1, 2, 3])
float_arr = np.array([1.5, 2.7, 3.9])
complex_arr = np.array([1+2j, 3+4j, 5+6j])
str_arr = np.array(['a', 'bc', 'def'])

print("Целые + Вещественные:", int_arr + float_arr)
print("Целые * Комплексные:", int_arr * complex_arr)
print("Строки (конкатенация):", np.char.add(str_arr, 'xyz'))

print("\n=== Часть 1.3: Тригонометрические функции ===")
# 3. Тригонометрические операции
x1 = np.array([0, np.pi/2, np.pi])
x2 = np.array([np.pi/4, np.pi/3, np.pi/6])

y = np.sin(x1) + np.cos(x2)
print("x1 =", x1)
print("x2 =", x2)
print("sin(x1) + cos(x2) =", y)

print("\n=== Часть 1.4: Массивы из нулей и единиц ===")
# 4. Специальные массивы
mas0 = np.zeros(6)
mas1 = np.ones(20)

print("Массив из 6 нулей:", mas0)
print("Массив из 20 единиц:", mas1)

print("\n=== Часть 1.5: Работа с элементами массивов ===")
# 5. Операции с элементами массивов
A = np.array([-5, 3, -2, 8, 0, -1, 4, 6])
print("Исходный массив A:", A)
print("Обратный порядок:", A[::-1])
print("Сумма положительных элементов:", A[A > 0].sum())

months = np.array(['январь', 'февраль', 'март', 'апрель', 'май', 'июнь'])
print("Весенние месяцы:", months[2:5])