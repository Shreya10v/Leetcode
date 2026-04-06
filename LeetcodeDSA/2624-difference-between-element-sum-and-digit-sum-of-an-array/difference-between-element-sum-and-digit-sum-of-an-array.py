class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        e,d=0,0
        for i in nums:
            e+=i
            while i!=0:
                r=i%10
                d+=r
                i=i//10
        return abs(e-d)
        