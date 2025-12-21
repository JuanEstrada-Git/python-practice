def keep_lowercase(string):
    result = ""

    for i in string:
        if i.islower():
            result += i
    return result

    pass


print(keep_lowercase("ApPlE"))        #> pl
print(keep_lowercase("Coding"))       #> oding
print(keep_lowercase("PIano"))        #> ano
print(keep_lowercase("SUPREME"))      #> ""