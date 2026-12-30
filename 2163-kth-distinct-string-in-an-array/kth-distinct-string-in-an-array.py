class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        l = []
        for item in arr:
            if arr.count(item) == 1:
                l.append(item)
        
        if k > len(l):
            return ""
        else:
            return l[k - 1]


        