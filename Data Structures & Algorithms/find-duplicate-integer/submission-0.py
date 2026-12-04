class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seenNums = set()
        for i in range(len(nums)):
            if nums[i] in seenNums:
                return nums[i]
            seenNums.add(nums[i])