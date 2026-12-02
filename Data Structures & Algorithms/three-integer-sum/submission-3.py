class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # we want to find j,k such that nums[i] = nums[j] + nums[k]
        nums.sort()
        triplets = []
        seenNums = set()
        for i in range(len(nums)):
            if nums[i] in seenNums: continue
            seenNums.add(nums[i])

            l, r = i+1, len(nums) - 1 
            while l < r:
                sumIdxs = nums[l] + nums[r] + nums[i]
                if sumIdxs < 0:
                    l += 1
                elif sumIdxs > 0:
                    r -= 1
                else:
                    triplets.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    # Skip duplicates for the second element
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    # Skip duplicates for the third element
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1

        return triplets

           



