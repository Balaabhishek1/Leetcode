class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # if (n == 1):
        #     return True
        # elif (n == 0):
        #     return False
        # temp = n
        # return True if temp%2 == 0 and self.isPowerOfTwo(temp/2) else False

        return True if n>0 and (n & n-1 == 0) else False