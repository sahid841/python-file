#given a list of numbers, count how many are positive

number = [1, -2, 3, 4, -5, 6, -7, 8, 9, -10]

count = 0
for i in number:
    if i > 0:
        count += 1

print(f"Count of positive numbers: {count}")




        