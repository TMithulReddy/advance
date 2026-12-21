def fun(l):
    if len(l) == 0:
        return 
    x = l.pop(-1)
    fun(l)
    l.insert(0,x)
    return l
l = [3,2,4,2,1,23,4]
print(fun(l))