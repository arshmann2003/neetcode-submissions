class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Target = num1 + num2
        # num2 = Target - num1, check for existence of num2

        seenNums = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seenNums:
                return [seenNums[complement], i]
            seenNums[num] = i