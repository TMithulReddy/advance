#k continuous gifts

l=[5,6,6,7,7,6,7,7,5]
k=2
d={}
m=0
i=0
j=0
# for j in range(i,len(l)):
#     d[l[j]]=d.get(l[j],0)+1
#     if len(d)==k:
#         if max<sum(d.values()):
#             max=sum(d.values())
#     if len(d)>k:
#         del d[next(iter(d))]
#         i+=1   
# print(max)     
# j=0

# while(j<len(l)):
#     d[l[j]]=d.get(l[j],0)+1
#     if len(d)>k:
#             d[l[i]]-=1
#             if (d[l[i]]==0):
#                 d.pop(l[i])
#             i+=1
#     if len(d)==k:
#         m=max(m,j-i+1)
#     j+=1
# print(m)    
s="abaccdeeefeeda"

while(j<len(s)):
    d[s[j]]=d.get(s[j],0)+1
    if len(d)>3:
        del d[next(iter(d))]
        i+=1
    if len(d)==3:
        if m<sum(d.values()):
            m=sum(d.values())
    j+=1    
print(m)        
