def check_absence(name, name_list):
    return name not in name_list

    pass


names = ["Alice", "Bob", "Charlie", "Diana"]

print(check_absence("Eve", names))      # True
print(check_absence("Bob", names))      # False
print(check_absence("Alice", names))    # False
print(check_absence("Frank", names))    # True