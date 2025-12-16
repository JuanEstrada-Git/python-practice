def recursive_countdown(n):
    if n <= 0:
        return
    else:
        print(n)
        recursive_countdown(n-1)

print(recursive_countdown(5)) #> 5 4 3 2 1