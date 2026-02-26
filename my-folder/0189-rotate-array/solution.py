class Solution(object):
    def rotate(self, nums, k):
        n=len(nums)
        nums2=[]
        k=k%n
        j=-1
        for i in range(n):
            nums2.append(nums[n-i-1])       
        for i in range(k):
            nums[i]=nums2[k-i-1]
        for i in range(k,n):
            nums[i]=nums2[j]
            j-=1

