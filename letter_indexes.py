def vowel_in_name(name):
    vowels = ["a","e","i","o","u"]

    for i in vowels:
        return name[0].lower() == vowels[i]
    

print(vowel_in_name("Alice"))  #> True
print(vowel_in_name("bob"))   #> False
print(vowel_in_name("Oscar"))   #> False
print(vowel_in_name("nina"))   #> True