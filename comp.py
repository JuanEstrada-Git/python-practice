def repeat_words(words,nums):
    return [words * n for word in words for n in nums]
    pass

print(repeat_words(["a", "b"], [1, 3]))
# ['a', 'aaa', 'b', 'bbb']

