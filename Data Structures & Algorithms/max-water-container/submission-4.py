class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxWaterStored = 0
        while l < r:
            waterStored = min(heights[l], heights[r]) * (r - l)
            maxWaterStored = max(maxWaterStored, waterStored)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return maxWaterStored