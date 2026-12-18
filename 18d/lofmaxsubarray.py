# Maximum length of Subarray With some of Subarray is equal to 5

l=[1,1,0,0,1,0,1,1,1,0,0,1,1,]
k=2
i=0

max=0
for j in range(len(l)):
    l1=l[i:j+1]
    while l1.count(0)>k:
        i+=1
        l1=l[i:j+1]
    x=0
    a=0
    while a<=k and x<len(l1):
        if l1[x]==0:
            a+=1
            l1[x]=1
        x+=1
    if all(x==1 for x in l1):
        if len(l1)>max:
            max=len(l1)    
            
print(max)