class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # want to find sum of three indices that = 0 
        # no duplicate triplets
        # sort array, for each index use two pointers to find the remaining 2 indexes
        # num1 should be distinct because after each iteration all triplets with that number first are found
        res = []
        nums = sorted(nums)
        seenNums = set()

        for i in range(len(nums)):
            if nums[i] in seenNums:
                continue
            seenNums.add(nums[i])

            l = i + 1
            r = len(nums) - 1
            while l < r:
                sumIdxs = nums[i] + nums[l] + nums[r]
                if sumIdxs < 0: # too small need to increment l
                    l += 1
                elif sumIdxs > 0: # too big need to decrement r
                    r -= 1
                else:   # triplet found increment l, decrement r
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < len(nums) and nums[l] == nums[l-1]:
                        l += 1
                
        return res









