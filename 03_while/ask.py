question = "Есть смена? (да/нет) "
answer = input(question).lower()
while not answer == "да" and not answer == "нет":
    print("Не понял, еще раз")
    answer = input(question).lower()
print("Принято")