def char_count(letter, string):
    count = 0

    for i in string:
        if i.lower() == letter.lower():
            count += 1
    return count

print(char_count("a", "App Academy"))         #> 1
print(char_count("c", "Chamber of Secrets"))  #> 1
print(char_count("b", "big fat bubble"))      #> 4