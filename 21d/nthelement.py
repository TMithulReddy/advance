def delete(l, n):
    if n == 0:
        return l[1:]

    return [l[0]] + delete(l[1:], n-1)

l = [10, 20, 30, 40, 50]
print(delete(l, 2))
    