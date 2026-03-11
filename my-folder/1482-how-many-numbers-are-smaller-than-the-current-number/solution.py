class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        n=len(nums)
        nums2=[]
        for i in range(n):
            count=0
            for j in range(0,n):
                if j==i:
                    pass
                elif nums[i]>nums[j]:
                    count+=1
            nums2.append(count)
        return nums2
