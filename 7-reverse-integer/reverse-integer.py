class Solution(object):
    def reverse(self, x):
        #-2,147,483,648         2,147,483,647
        # negative = False
        # if x < 0:
        #     negative = True
        #     x = -x
        # s = str(x)
        # s = s[::-1]
        # num = int(s)
        # if negative:
        #     num = -num
        # if num < -2147483648 or num > 2147483647:
        #     return 0
        
        # return num

        INT_MAX = 2147483647
        negative = x < 0
        x = abs(x)
        rev = 0
        while x != 0:
            pop = x %10
            x //= 10

            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and pop >7):
                return 0

            rev = rev *10 + pop
        return -rev if negative else rev


        