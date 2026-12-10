def is_even(n):
    return n % 2 == 0


print(is_even(4))
print(is_even(7))
print(is_even(0))

number = int(input("Введите число: "))
if is_even(number):
    print("Четное")
else:
    print("Нечетное")
# предсказание True, False, True потому что 0 % 2 = 0