def calc(c, e):
    if c > e: return 0
    if c == e: return 1
    if int(str(c)[-1]) > int(str(c)[-2]):
        return calc(c + 1, e) + calc(int(str(c)[-3] + str(c)[-1] + str(c)[-2]), e)
    return calc(c + 1, e)

print(calc(100, 141))