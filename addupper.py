def add_upper(string):
    result = ""

    for i in string:
        if i == i.upper():
            result += i
    return result

print(add_upper("ApPlE"))        #> APE
print(add_upper("Coding"))       #> C
print(add_upper("PIano"))        #> PI
print(add_upper("SUPREME"))      #> SUPREME