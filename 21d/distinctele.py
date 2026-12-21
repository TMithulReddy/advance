s = 'abaccdeeefeeda'
k = 3
f = {}
m = 0
j = 0
for i in range(len(s)):
    f[s[i]] = f.get(s[i],0)+1
    while len(f) > k:
        f[s[j]] -= 1
        if f[s[j]] == 0:
            del f[s[j]]
        j += 1
    m = max(m,i-j+1)
print(m)