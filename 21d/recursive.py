def fun(n):
    if(n==0):
        return
    fun(n-1)
    print(5-n)
fun(4)
