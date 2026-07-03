class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        low,high=0,k-1
        n=len(nums)

        win_sum=0
        for i in range(k):
            win_sum+=nums[i]

        res=win_sum/k

        if n==1:
            return win_sum/k

        while high<n-1:
            high+=1
            win_sum=win_sum-nums[low]+nums[high]         
            low+=1
            res=max(res,win_sum/k)

        return res












        