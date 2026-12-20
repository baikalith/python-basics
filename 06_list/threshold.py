def count_above_threshold(threshold, numbers):
    count = 0
    for number in numbers:
        if number > threshold:
            count = count + 1
    return count

ex1 = [12000, 9500, 15000, 8000]
ex2 = [3, 7, 1]

print(count_above_threshold(10000, ex1))
print(count_above_threshold(5, ex2))