class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l=0
        r=n
        nums2=[]
        for i in range(n):
            print(l,r)
            nums2.append(nums[l])
            nums2.append(nums[r])
            l+=1
            r+=1
        return nums2


        
