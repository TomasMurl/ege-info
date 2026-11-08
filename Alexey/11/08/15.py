b = list(range(32, 426))
c = list(range(130, 481))
d = list(range(290, 576))
a = list(range(577))    # для максимума берём полный список
for x in range(577):
    if not((((x in c) <= (x not in d)) and
            (x in a) and (x not in b)) == 0):
        a.remove(x)
print(len(a)-1)