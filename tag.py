def max_char_count(counts):
    max_char = None
    max_count = 0

    for i in counts:
        if counts[i] > max_count:
            max_char = i
            max_count = counts[i]
    
    return max_char,max_count

print(max_char_count({'a': 1, 'l': 2}))
# ('l', 2)

print(max_char_count({'a': 2, 'b': 2}))
# ('a', 2)  (tie is fine for now)
