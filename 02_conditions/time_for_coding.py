answer =  input("Есть смена сегодня? (да/нет): ").lower()
if answer == "да" or answer == "нет":
    has_shift = answer == "да"
    hour = int(input("Который час? "))
    if not has_shift or hour < 17:
        print("Есть время на код")
    else:
        print("Только минимум")
else:
    print("Не понял тебя")