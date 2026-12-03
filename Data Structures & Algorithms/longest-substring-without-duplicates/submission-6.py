class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        seenChars = set()
        for r in range(len(s)):
            while s[r] in seenChars:
                seenChars.remove(s[l])
                l += 1
            seenChars.add(s[r])
            res = max(res, r - l + 1)
        return res
            

                
