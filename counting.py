def has_more_than_three_digits(n):
    l = len(str(n))
    if n < 0:
        l = l - 1
    return l > 3



print(has_more_than_three_digits(123))      #> False
print(has_more_than_three_digits(1234))     #> True
print(has_more_than_three_digits(-9999))    #> True
print(has_more_than_three_digits(0))         #> False
print(has_more_than_three_digits(100))       #> False

