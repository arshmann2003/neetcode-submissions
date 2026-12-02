class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        seenNums = set()

        for i in range(len(nums)):
            if nums[i] in seenNums:
                continue
            seenNums.add(nums[i])

            l = i + 1
            r = len(nums)-1
            while l < r:
                sumIdxs = nums[i] + nums[l] + nums[r]
                if sumIdxs < 0:
                    l += 1
                elif sumIdxs > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < len(nums) - 1 and nums[l] == nums[l-1]:
                        l += 1            
        return res
            



