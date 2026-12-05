class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # base case
        if len(s1) > len(s2):
            return False


        l, r = 0,0

        while r < len(s2):

            while r - l + 1 < len(s1):
                r += 1

            if Counter(s1) == Counter(s2[l:r+1]):
                return True

            l += 1
            r += 1

        return False
            


