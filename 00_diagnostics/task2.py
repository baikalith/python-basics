hour = int(input("Введите час: "))
if hour > 23 or hour < 0:
    print("Такого часа нет")
elif 6 <= hour < 12:
    print("утро")
elif 12 <= hour < 18:
    print("день")
elif 18 <= hour < 23:
    print("вечер")
else:
    print("ночь")