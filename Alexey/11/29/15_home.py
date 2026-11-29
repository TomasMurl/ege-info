def f(x, y):
    return (y > A) or (218 != (7*y + 13*x)) or (A < x)

for A in range(1, 2000):
    if all(f(x, y) for x in range(1, 2000) for y in range(1, 2000)):
        print(A)