class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=0
        lowest=0
        best=nums[0]
        for i in nums:
            total+=i
            if total-lowest>best:
                best=total-lowest
            if total<lowest:
                lowest=total
        return best