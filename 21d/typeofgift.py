l = [5,6,6,7,7,6,7,5]
m = 0
f = {}
j = 0
for i in range(len(l)):
    f[l[i]] = f.get(l[i],0)+1
    while len(f) > 2:
        f[l[j]] -= 1
        if f[l[j]] == 0:
            del f[l[i]]
        j += 1
    m = max(m,i - j + 1)
print(m)