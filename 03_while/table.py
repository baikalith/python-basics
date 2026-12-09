question = "Введите число от 1 до 10: "
num = int(input(question))
end = 0
while num < 0 or num > 10:
    print("Вы ввели число больше 10 или меньше 0")
    num = int(input(question))
while end < 10:
    end = end + 1
    print(f"{num} x {end} = {num*end}")