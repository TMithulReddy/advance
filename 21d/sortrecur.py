def fun(l,i):
    if i == len(l) - 1:
        return l
    j = i + 1
    while j < len(l):
        if l[j] < l[i]:
            l[i], l[j] = l[j], l[i]
        j += 1
    return fun(l,i+1)
l = [3,2,4,2,1,23,4]
print(fun(l,0))
