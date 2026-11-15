def calc(c, e):
    if c < e: return 0
    if c == e: return 1
    return calc(c - 2, e) + calc(c // 2, e)

print(calc(38, 16) * calc(16, 2))