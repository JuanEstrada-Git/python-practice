try:
    print(x)
except NameError as (e):
    print(e)
finally:
    print('I happen regardless of any exceptions.')