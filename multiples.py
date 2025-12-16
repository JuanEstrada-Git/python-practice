def multiples(number, n):
    result = []
    current = number

    for _ in range(n):
        result.append(current)
        current = current + number
    return result


print(multiples(2, 5))   # [2, 4, 6, 8, 10]
print(multiples(3, 4))   # [3, 6, 9, 12]
print(multiples(5, 3))   # [5, 10, 15]
print(multiples(10, 1))  # [10]