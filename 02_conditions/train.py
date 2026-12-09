question1 = "Введите час окончания пар: "
question2 = "Введите минуту окончания пар: "
question3 = "Во сколько электричка (введите час): "
question4 = "Во сколько электричка (введите минуты): "
end_hour = int(input(question1))
end_minute = int(input(question2))
train_hour = int(input(question3))
train_minute = int(input(question4))
end_total_minute = (end_hour * 60 + end_minute)
train_total_minute = (train_hour * 60 + train_minute)
wait = train_total_minute - end_total_minute
if wait > 10:
    print(f"Ждать {wait} мин")
elif wait <= 0:
    print("Не успеешь")
else:
    print("Беги!")