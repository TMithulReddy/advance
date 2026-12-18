l=[5,2,2,1,0,5,2,3,5,5]
# i=0
# c=0
# s=[l[i]]
# for j in range(1,len(l)):
#     s.append(l[j])
#     while s and sum(s)==10 or sum(s)>10:
#         if sum(s)==10:
#             c+=1
#         i+=1
#         print(s)
#         s.pop(0)

# print(c) 


# mam'code
i=0
j=0
c=0
s=0
k=10
while(j<len(l)):
    s=s+l[j]
    while(s>k):
        s=s-l[i]
        i+=1
    if(s<=k)    :
        j+=1
        if(s==k):
            print(l[i:j])
            c+=1
print(c)


# fix for my code
# l=[5,2,2,1,0,5,2,3,5,5]
# i=0
# c=0
# s=[l[i]]
# for j in range(1,len(l)):
#     s.append(l[j])
#     while sum(s)>10:
#         s.pop(0)
#     if sum(s)==10:
#         c+=1
#         print(s)
#         i=0
#         while i<len(s)-1 and s[i]==0:
#             i+=1
#             c+=1
#             print(s[i:])
# print(c)
