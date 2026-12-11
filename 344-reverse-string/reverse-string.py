class Solution(object):
    def reverseString(self, s):
        l= len(s)-1
        for i in range(0,l):
            if i==l or l<i:
                break
            s[i],s[l] = s[l], s[i]
            l = l-1

        return s

        