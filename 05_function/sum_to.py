def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total


print(sum_to(100))
print(sum_to(10) + sum_to(5))
# должен быть 5050, 70