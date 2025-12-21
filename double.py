print("** Doubling Penny **")

count = 0
total = 0

while total < 1000000:
    if total == 0:
        total = 0.01
    else:
        total *= 2
    count += 1