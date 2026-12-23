#maximum-sum-of-distinct-subarrays-with-length-k/)

class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n=len(nums)
        l=[-1]*100001
        p=[0]*(n+1)
        a=0
        b=0
        x=[]
        y=[]
        s="njaal js"
        for c,d in enumerate(nums):
            p[c+1]=p[c]+d
            e=l[d]
            if e>=a:
                a=e+1
            if c-a+1==k:
                f=p[c+1]-p[a]
                if f>b:
                    b=f
                a+=1
            l[d]=c
        return b
        