class Solution(object):
    def reverse(self, x):
        #-2,147,483,648         2,147,483,647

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


        