files = ('one.txt', 'two.txt', 'three.txt')

for filename in files:
    try:
        f = open(filename, 'r')
        lines = f.readlines()
        print(filename, 'has', len(lines), 'lines')
        f.close()
    except OSError:
        print('cannot open', filename)