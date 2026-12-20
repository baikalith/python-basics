revenues = [12000, 9500, 15000, 8000]
total = 0
count = 1
for revenue in revenues:
    total = total + revenue
    print(f"Смена {count}: {revenue}")
    count = count + 1

print(f"Итого: {total}")



