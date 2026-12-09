answer = input("Есть смена? (да/нет): ")
if answer == "да" or answer == "нет":
    print("понял тебя")
    has_shift = answer == "да"
    if has_shift:
        print("Смена есть")
    else:
        print("Смены нет")
else:
    print("Не понял")