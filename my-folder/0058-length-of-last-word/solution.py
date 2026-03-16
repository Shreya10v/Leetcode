class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        c=0
        n=len(s)
        i=n-1
        while s[i]==" ":
            i-=1
            
        while i>=0:
            if s[i]!=" ":
                c+=1
            else:
                return c
            i-=1
        return c 
