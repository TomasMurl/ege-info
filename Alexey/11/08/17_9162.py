m = [int(line) for line in open('17-471.txt')]

max_33 = max(x for x in m if abs(x) %100 == 33 )

max_sum = -10000000
d = 0
for i in range(len(m)-2):
    a,b,c = m[i], m[i+1], m[i+2]
    p = 0
    for j in [a, b, c]:
        if 9<abs(j)<100:
            p += 1
    if p == 2 and ((a+b+c)**2 < max_33):
        d += 1
        max_sum = max(a+b+c, max_sum)
        print(a, b, c)
print(d, max_sum)