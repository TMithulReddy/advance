def fun(l,t):
    if (len(l) == 0 or l[-1] <= 1):
        l.append(t)
        return
    if l[-1] > t:
        x = l.pop(-1)
        fun(l,t)
        fun(l,x)
        return