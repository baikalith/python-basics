question = "Число: "
sum = 0
num = int(input(question))
while num != 0:
    sum = sum + num
    num = int(input(question))
print(f"Сумма {sum}")
