class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        nums2=[]
        n=len(nums)
        for i in range(n):
            index=abs(nums[i])-1
            if nums[index]>0:
                nums[index]*=-1
            
        for i in range(n):
            if nums[i]>0:
                nums2.append(i+1)
        return nums2
                

