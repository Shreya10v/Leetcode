class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        dict={}
        for i in range(n):
            dict[nums[i]]=dict.get(nums[i],0)+1
        for key,val in dict.items():
            if val>n//2:
                return key
        
