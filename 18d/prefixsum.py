#prefix sum
l=[2,1,6,-1,2,-3,-4,-1]
p=[0]
for i in range(len(l)):
    p.append(p[-1]+l[i])
p.pop(0) 
i=4
j=7
print(p[j]-p[i-1])
