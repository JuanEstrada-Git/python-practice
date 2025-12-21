def print_upper(s):
    i = 0

    while i < len(s):
        if s[i].isupper():
            print(s[i])
        i += 1
    pass


print_upper("HeLLo")
# H
# L
# L