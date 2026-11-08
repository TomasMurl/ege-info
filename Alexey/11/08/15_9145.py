for A in range(1500000):
    if all(x * y < A for x in range(486) for y in range(2500)):
        print(A)