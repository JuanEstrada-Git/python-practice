def is_mirror(word1, word2):
    rev = "".join(reversed(word1)).lower()
    return rev == word2

print(is_mirror("abc", "cba")  )    # True
print(is_mirror("hello", "olleh")) # True
print(is_mirror("test", "test"))   # False
print(is_mirror("car", "rac"))  # True