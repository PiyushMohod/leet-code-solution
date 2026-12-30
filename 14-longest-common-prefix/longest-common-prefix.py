class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        l=strs[0]
        for string in strs[1:]:
            while not string.startswith(l):
                l=l[:-1]
                if not l:
                    return ""
        return l
             
            