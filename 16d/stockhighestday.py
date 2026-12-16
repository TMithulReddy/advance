l=[10,4,5,90,120,80]
a=[]
s=[]
for i in range(len(l)):
    while s and l[s[-1]]<=l[i]:
        s.pop()
    if s:
        a.append(i-s[-1])
    else:
        a.append(i+1)
    s.append(i)
print(a)
