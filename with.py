files = ('one.txt', 'two.txt', 'three.txt')

for filename in files:
    try:
        with open(filename, 'r') as f:
            print(filename, 'opened succesfully')
            print(filename, 'has', len(f.readlines()), 'lines')
        except OSError:
            print('cannot open file', filename)
