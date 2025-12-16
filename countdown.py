def countdown(n):
    result = []
    current = n

    while current >= 0:
        result.append(current)
        current = current - 1
    return result

print(countdown(3))  # [3, 2, 1, 0]
print(countdown(0))  # [0]
print(countdown(1))  # [1, 0]