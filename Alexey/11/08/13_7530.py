def calc(c, e):
    if c>e: return 0
    if c==e: return 1
    return calc(c+1, e) + calc(c+2, e) + calc(c+3, e)

print(calc(5, 7) * calc(7, 11))