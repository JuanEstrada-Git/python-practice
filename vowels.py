def count_vowel(string):
    count = 0
    vowel = "aeiou"

    for i in string:
        if i.lower() in vowel:
            count += 1
    return count


print(count_vowel("apple"))            #> 2
print(count_vowel("App Academy"))      #> 4
print(count_vowel("Coding"))           #> 2
print(count_vowel("xyz"))              #> 0