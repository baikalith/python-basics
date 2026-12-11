question = "Введите число: "
num = int(input(question))
rest = num
digits = 1
if rest < 0:
    rest = rest * -1
while rest >= 10:
    rest = rest // 10
    digits = digits + 1
if digits == 1:
    print(f"В числе {num} 1 цифра")
elif digits > 4:
    print(f"В числе {num} {digits} цифр")
else:
    print(f"В числе {num} {digits} цифры")

# предсказание 3056 - В числе 3056 4 цифры, 7 В числе 7 1 цифра, 7 В числе 0 1 цифра

# по ходу работы столкнулся с ошибкой   NameError: name 'digits' is not defined. Did you mean: 'digitы'?
# исправил имя переменной с digitы на digits была опечатка

'''Вывод: 
Введите число: 3056
В числе 3056 4 цифры

Введите число: 7
В числе 7 1 цифра

Введите число: 0
В числе 0 1 цифра
'''