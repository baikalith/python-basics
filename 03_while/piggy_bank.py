question_goal = "Какую сумму хотите накопить?: "
question_daily_deposit = "Сколько в день вы будете откладывать?: "
goal = int(input(question_goal))
daily_deposit = int(input(question_daily_deposit))
while goal < 0:
    print("Цель не может быть меньше 0 попробуйте еще раз")
    goal = int(input(question_goal))
while daily_deposit < 1 and goal > 0:
    print("Вы никогда не накопите нужную сумму! Попробуйте еще раз")
    daily_deposit = int(input(question_daily_deposit))
saving = 0
day = 0
while saving < goal:
    saving = saving + daily_deposit
    day = day + 1
print(f"Вы накопите {goal} через {day} дней")
    