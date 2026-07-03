class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        n=len(nums)
        nums.sort()
        low=0
        high=k-1
        res=float('inf')
        if n==1:
            return 0
        while high<n:
            diff=nums[high]-nums[low]
            res=min(res,diff)
            high+=1
            low+=1
        return res