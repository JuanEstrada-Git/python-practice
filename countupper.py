def count_upper(string):
    count = 0

    for i in string:
        if i.isupper():
            count += 1
    return count

    pass

print(count_upper("ApPlE"))        #> 3
print(count_upper("Coding"))       #> 1
print(count_upper("PIano"))        #> 2
print(count_upper("SUPREME"))      #> 7