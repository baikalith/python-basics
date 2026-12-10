def ask_number(low, high):
    question = f"Введите число от {low} до {high}: "
    num = int(input(question))
    while num > high or num < low:
        print("Введите число в диапазоне!")
        num = int(input(question))
    return num


def total():
    a = ask_number(1, 10)
    b = ask_number(1, 100)
    return a + b


print(f"Сумма: {total()}")


# предсказание при вводе 7 и 50 будет 57