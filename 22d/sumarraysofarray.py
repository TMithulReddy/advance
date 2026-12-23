def fun(l,t):
    global r
    if len(l)==0:
        r.append(t)
        return
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    fun(l[l:],t1)
    fun(l[1:],t2)
l=[1,1,2,1]    
t=[]
m=2
z=[]
r=[]
p=[]
fun(1,t)
print(r)
for i in r:
    p.append(sum[i])
    if sum(i)==m:
        z.append(i)
print(p)        
print(z)#things which match target
print(sum(p))
