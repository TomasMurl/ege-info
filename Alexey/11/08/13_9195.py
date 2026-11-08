def calc(c, e):
    if c > e: return 0
    if c == e: return 1
    if str(c).count('1'):
        return calc(c+1, e) + calc(int(str(c).replace('1', '3')), e)
    return calc(c+1, e)

print(calc(11, 94))