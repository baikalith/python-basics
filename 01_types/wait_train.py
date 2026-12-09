end = 13 * 60 + 40
train = 15 * 60 + 26
waiting = train - end
print(f"Ждать {waiting // 60} ч {waiting % 60} мин.")