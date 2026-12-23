class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        def build(x):
            a=[]
            for i in x:
                if i!='#':
                    a.append(i)
                elif a:
                    a.pop()
            return a
        return build(s)==build(t)
        