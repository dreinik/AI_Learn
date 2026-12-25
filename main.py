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

print("Наибольшее число:", biggest_number(ask_3_numbers()))

