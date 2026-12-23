class Solution(object):
    def subsets(self,nums):
        l=nums[:]
        s=[[]]
        i=0
        j=len(s)
        while l:
            s.append(s[i]+[l[0]])
            i+=1
            if i==j:
                i=0
                l.pop(0)
                j=len(s)
        return s
