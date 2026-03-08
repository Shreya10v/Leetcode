class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n=len(nums)
        max_diff=float('inf')
        res=0
        for i in range(n-2):
            left=i+1
            right=n-1

            while left<right:
                total=nums[i]+nums[left]+nums[right]
                diff=abs(target-total)

                if max_diff>diff:
                    max_diff=diff
                    res=total
                
                if total==target:
                    return res

                if total<target:
                    left+=1
                else:
                    right-=1
        return res
