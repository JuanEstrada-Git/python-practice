def remove_vowels(string):
    result = ""
    vowel = "aeiouAEIOU"

    for i in string:
        if i not in vowel:
            result += i
    return result
    pass


print(remove_vowels("apple"))        #> ppl
print(remove_vowels("Coding"))       #> Cdng
print(remove_vowels("SUPREME"))      #> SPRM
print(remove_vowels("AEiou"))        #> ""
