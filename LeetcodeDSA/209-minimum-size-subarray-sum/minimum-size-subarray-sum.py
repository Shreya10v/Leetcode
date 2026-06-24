class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        low,high=0,0
        n=len(nums)
        sum=0
        res=float('inf')
        for high in range(n):
            sum+=nums[high]
            while sum>=target:
                minlen=high-low+1
                res=min(res,minlen)
                sum-=nums[low]
                low+=1
            high+=1
        return 0 if res==float('inf') else res
