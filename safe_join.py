items = ["apple", "banana", "cherry", "orange"]

try:
    result = ",".join(items)
    print(result)
except TypeError:
    print("Error: all items must be strings")