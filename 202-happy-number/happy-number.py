class Solution(object):
    def isHappy(self, n):
        def getNextNumber(n):
            sos = 0
            while n > 0:
                dig = n%10
                sos += dig * dig
                n //= 10
            return sos
        slow = n
        fast = getNextNumber(n)

        while fast != 1 and slow != fast:
            slow = getNextNumber(slow)
            fast = getNextNumber(getNextNumber(fast))

        return fast == 1