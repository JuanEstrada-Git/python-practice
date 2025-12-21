def sum_of_factorials(n):
    sum = 0
    for i in range(1, n+1):
        sum += factorial(i)
    return sum

print(sum_of_factorials(3))   # 9
print(sum_of_factorials(5))   # 153