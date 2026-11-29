B = list(range(36, 76))
C = list(range(60, 111))
a = list(range(150))
for x in range(150):
    if (not (x in a)) <= ((x in B) == (x in C)):
        a.remove(x)

print(a)