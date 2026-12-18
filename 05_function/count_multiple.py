def is_divisible(dividend, divisor):
    return dividend % divisor == 0


def ask_number(text):
    num = int(input(f"Введите {text}: "))
    while num < 1:
        print(f"{text} не может быть меньше 1!")
        num = int(input(f"Введите {text}: "))
    return num


def count_multiples(n, divisor):
    total = 0
    for i in range(1, n + 1):
        if is_divisible(i, divisor):
            total = total + 1
    return total


n = ask_number("N")
divisor = ask_number("Делитель")
result = count_multiples(n, divisor)
print(f"От 1 до {n} делится чисел: {result}")





