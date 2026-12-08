class Solution(object):
    def findGCD(self, nums):
        smallest = min(nums)
        largest = max (nums)

        # for gcd in range(smallest, 0, -1):
        #     if smallest % gcd ==0 and largest % gcd ==0:
        #         return gcd--------------------------------
        while largest != 0:
            smallest, largest = largest , smallest % largest
        return smallest
