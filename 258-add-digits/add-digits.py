class Solution:
    def addDigits(self, num: int) -> int:
        while num >= 10:
            ans = 0
            while num > 0:
                ans += num % 10
                num = num//10
            num = ans    
        return num  
        # if num == 0:
        #     return 0
        # return 1 + (num-1) % 9 