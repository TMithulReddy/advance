l=[6,2,6,7,1,5,4]
s=[]
for i in range(len(l)):
    a=l[i]
    j=i
    for j in range(i+1,len(l)-1):
        if(l[i]<l[j]):
            a=a+l[i]
        else:
            break    
    for k in range(i-1,-1,-1):
        if(l[i]<l[k]):
            a=a+l[i]
        else:
            break
    s.append(a)
    
print(max(s))



