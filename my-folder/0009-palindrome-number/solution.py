class Solution:
    def isPalindrome(self, x: int) -> bool:
        x=str(x)
        rev=x[::-1]
        if x==rev:
            return True
        return False

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        '''r=0
        n=0
        x2=x
        while x>0:
            r=x%10
            n=n*10+r
            x=x//10
            print(r,n,x)
        if n==x2:
            return True
        return False
        '''
        
