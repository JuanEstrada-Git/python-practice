
def squares(n):
    result = []
    current = n

    for _ in range(n):
        result.append(current*current)
        current = current + 1 
    return result

print(squares(5))
# → [1, 4, 9, 16, 25]

print(squares(3))
# → [1, 4, 9]

print(squares(1))
# → [1]