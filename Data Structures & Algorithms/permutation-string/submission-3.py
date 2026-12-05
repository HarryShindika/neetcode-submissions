class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # base case
        if len(s1) > len(s2):
            return False

        match = Counter(s1)
         
        l, r = 0,len(s1) - 1

        curr = Counter(s2[l:r+1])

        while r < len(s2):

            if curr == match:
                return True

            curr[s2[l]] -= 1

            if curr[s2[l]] == 0:
                del curr[s2[l]]

            l += 1
            r += 1

            if r < len(s2):
                curr[s2[r]] += 1

        return False

        # time = O(m + n),m = length of s2 and n = length of s1. since n <= m, this simplifies to O(m)
        # space = O(1), all characters are lowercase letters
            


