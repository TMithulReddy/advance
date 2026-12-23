from collections import deque
l=[4,1,2,4,3,6,5,7,6]
a=l[0]
b=l[-1]
lm=[]
m=[]#min of lm rm
f=[]
rm=deque()
for i in range(len(l)):
    if l[i]<=a:
        lm.append(a)
    if l[i]>a:
        a=l[i]
        lm.append(a)
    if l[len(l)-i-1]<=b:
        rm.appendleft(b)
    if l[len(l)-i-1]>b:
        b=l[len(l)-i-1]    
        rm.appendleft(b)
for i in range(len(lm)):
    m.append(min(lm[i],rm[i]))
    f.append(m[i]-l[i])
print(f)    
print(sum(f))





