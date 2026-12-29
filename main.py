import numpy as np;

def ask_name():
    name = input("Введите ваше имя: ")
    return name

# ask_name()

def ask_3_numbers():
    numbers = []
    for i in range(3):
        number = int(input(f"Введите число {i + 1}: "))
        numbers.append(number)
    return numbers

# print("Массив чисел:", ask_3_numbers())

def mean_average(numbers):
    return sum(numbers) / len(numbers)

# print("Среднее арифметическое чисел:", mean_average(ask_3_numbers()))
def biggest_number(numbers):
    return max(numbers)

# print("Наибольшее число:", biggest_number(ask_3_numbers()))

a = np.array([1, 2, 3, 4, 5])
b = np.array([5, 4, 3, 2, 1])

# print("Сумма массивов a и b:", np.add(a, b))
# print("Разность массивов a и b:", np.subtract(a, b))
# print (a * 10)
# print(a * b)

c = np.array([
    [1, 2], 
    [3, 4]
])

d = np.array([
    [5, 6], 
    [7, 8]
])

# print(c @ d)  

e = np.empty((3, 2))
print("Пустой массив e:\n", e)

f = e.T
print("Транспонированный массив f:\n", f)

g = np.array([5, 10, 15, 20, 25])
# print(np.mean(g), np.sum(g), np.std(g), np.var(g), np.min(g), np.max(g), np.median(g))

h = np.array([
    [1, 2, 3], 
    [4, 5, 6] 
])

# print(h.sum(axis=0))  # Сумма по столбцам
# print(h.sum(axis=1))  # Сумма по строкам
import numpy as np;

def ask_name():
    name = input("Введите ваше имя: ")
    return name

# ask_name()

def ask_3_numbers():
    numbers = []
    for i in range(3):
        number = int(input(f"Введите число {i + 1}: "))
        numbers.append(number)
    return numbers

# print("Массив чисел:", ask_3_numbers())

def mean_average(numbers):
    return sum(numbers) / len(numbers)

# print("Среднее арифметическое чисел:", mean_average(ask_3_numbers()))
def biggest_number(numbers):
    return max(numbers)

# print("Наибольшее число:", biggest_number(ask_3_numbers()))

a = np.array([1, 2, 3, 4, 5])
b = np.array([5, 4, 3, 2, 1])

# print("Сумма массивов a и b:", np.add(a, b))
# print("Разность массивов a и b:", np.subtract(a, b))
# print (a * 10)
# print(a * b)

c = np.array([
    [1, 2], 
    [3, 4]
])

d = np.array([
    [5, 6], 
    [7, 8]
])

# print(c @ d)  

e = np.empty((3, 2))
print("Пустой массив e:\n", e)

f = e.T
print("Транспонированный массив f:\n", f)

g = np.array([5, 10, 15, 20, 25])
# print(np.mean(g), np.sum(g), np.std(g), np.var(g), np.min(g), np.max(g), np.median(g))

h = np.array([
    [1, 2, 3], 
    [4, 5, 6] 
])

# print(h.sum(axis=0))  # Сумма по столбцам
# print(h.sum(axis=1))  # Сумма по строкам
