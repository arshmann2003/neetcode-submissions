class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        l = 0
        seenChars = set()

        for r in range(len(s)):
            while s[r] in seenChars:
                seenChars.remove(s[l])
                l += 1


            seenChars.add(s[r])
            longest = max(longest, r - l + 1)
            r += 1
        
        return longest
        