class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        prefixProduct = 1
        for i, num in enumerate(nums):
            prefix[i] = prefixProduct
            prefixProduct *= num
        
        postfix = [1] * len(nums)
        res = [1] * len(nums)
        postfixProduct = 1
        for i in range(len(nums)-1, -1, -1):
            postfix[i] = postfixProduct
            res[i] = postfix[i] * prefix[i]
            postfixProduct *= nums[i]
            
        return res