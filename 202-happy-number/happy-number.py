class Solution(object):
    def isHappy(self, n):
        
        seen = []
        
        while n!= 1:
            sos= 0
            temp= n
            while temp > 0:
                dig = temp%10
                sos += dig * dig
                temp //= 10
            n= sos
            if n in seen:
                return False
            seen.append(n)

        return True

        