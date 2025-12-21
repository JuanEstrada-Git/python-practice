def cap_space(s):
    result = ""

    for i in s:
        if i.isupper():
            result += " "
        result += i
    return result.lower()

    pass


print(cap_space("iLoveMyTeapot"))