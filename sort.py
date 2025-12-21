words = ["bat", "apple", "cat", "ant"]

words.sort(key = lambda w: (len(w),w.lower()))
print(words)