def phrases_only(tup):
    return tuple(i for i in tup if " " in i)

print(phrases_only(("hello world", "python", "data science", "AI")))
# ('hello world', 'data science')

print(phrases_only(("one", "two", "three")))
# ()