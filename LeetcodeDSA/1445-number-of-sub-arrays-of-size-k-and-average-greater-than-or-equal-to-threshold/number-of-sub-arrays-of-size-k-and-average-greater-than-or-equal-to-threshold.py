class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        low,high=0,k-1
        c,s=0,0
        n=len(arr)
        for i in range(k):
            s+=arr[i]
        avg=s/k

        while high<n:
            if avg>=threshold:
                c+=1
            high+=1
            if high==n:
                break
            s=s+arr[high]-arr[low]
            avg=s/k
            low+=1
        
        return c

