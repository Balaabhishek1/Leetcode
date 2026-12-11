class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        d={}
        for ch in s:
            d[ch]= d.get(ch,0)+1
            
        for i,a in enumerate(s):
            if d[a]==1:
                return i
        return -1
        
        
        
        