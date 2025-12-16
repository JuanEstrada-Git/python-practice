def repeat_value(value,n):
    result = []

    for _ in range(n):
        result.append(value)
    return result


print(repeat_value("a", 5))
# → ["a", "a", "a", "a", "a"]

print(repeat_value(7, 3))
# → [7, 7, 7]

print(repeat_value(True, 4))
# → [True, True, True, True]