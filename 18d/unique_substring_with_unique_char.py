s="a,b,c,d,a,b,d,a,a,e,c,a,b,d"
l=s.split(',')
i=0
max=0
for j in range(len(l)):
    x=l[i:j+1]
    print(x)
    if len(set(x))==len(x):
        max=len(x)
        print(max)
        
    while x and len(set(x))<len(x):
        x.pop(0)
        i+=1
        x=l[i:j+1]
        if len(set(x))==len(x):
                max=len(x)
print(max)        


