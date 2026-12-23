#best time to buy and sell
class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        mx=float('inf')
        m=0
        for i in prices:
            if i<mx:
                mx=i
            elif i-mx>m:
                m=i-mx
        return m        

    