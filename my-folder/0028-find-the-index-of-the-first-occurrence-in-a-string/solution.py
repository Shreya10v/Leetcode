class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m=len(haystack)
        n=len(needle)
        
        for i in range(m):
            j=0
            k=i
            while k<m and j<n:
                if haystack[k]==needle[j]:
                    j+=1
                else:
                    break
                k+=1
            if j==n:
                return i
        
        return -1
                
