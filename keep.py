def keep_letters(string):

    result = ""
    
    for i in string:
        if i.isalpha():
            result += i
    return result

    pass


print(keep_letters("H3ll0 W0rld!"))   #> HllWrld
print(keep_letters("Python_3.11"))   #> Python
print(keep_letters("A+B=C"))         #> ABC
print(keep_letters("12345"))         #> ""