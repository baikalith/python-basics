question = "Угадайте число: "
secret = 7
guess = int(input(question))
attempts = 1
while secret != guess:
    attempts = attempts + 1
    if secret > guess:
        print("Больше")
        guess = int(input(question))
    elif secret < guess:
        print("Меньше")
        guess = int(input(question))
print(f"Угадали за {attempts} попыток")
