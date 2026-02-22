class Solution(object):
    def twoSum(self, nums, target):
        n=len(nums)
        dict={}
        for i in range(n):
            j=target-nums[i]
            if j in dict:
                return [i,dict[j]]
            dict[nums[i]]=i
        
            
