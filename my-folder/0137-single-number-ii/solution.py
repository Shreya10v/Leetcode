class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            c=nums.count(nums[i])
            if c==1:
                return nums[i]
