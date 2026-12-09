high = 100
low = 1
attempts = 1
liar = False
guess = ((high - low) // 2) + low
answer = input(f"Это {guess}? ").lower()
while answer != "да" and liar == False:
    if answer == "больше":
        low = guess + 1
        attempts = attempts + 1
    elif answer == "меньше":
        high = guess - 1
        attempts = attempts + 1
    else:
        print("Не понял еще раз")
    guess = ((high - low) // 2) + low
    answer = input(f"Это {guess}? ").lower()
    if high < low:
        print("Это ложь! ")
        liar = True
if liar == False:
    print(f"Угадал за {attempts} попыток")
else:
    print("Вы заблокированы за ложь!")

