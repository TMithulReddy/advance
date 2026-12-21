def palindrome(l, i, j):
    if i >= j:
        return True

    if l[i] != l[j]:
        return False

    return palindrome(l, i+1, j-1)
l=[1,2,3]
print(palindrome(l,0,len(l)-1))