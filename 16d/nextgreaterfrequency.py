 

l=[1,2,1,3,4,3,3,2,4,2,1,2]
s=[]
ans=[]
for i in range(len(l)-1,-1,-1):
    while s and l.count(s[-1])<=l.count(l[i]):
        s.pop()
    ans.append(s[-1] if s else -1)
    s.append(l[i])
ans.reverse()
print(ans)