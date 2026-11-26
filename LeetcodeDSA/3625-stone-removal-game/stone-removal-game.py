class Solution:
    def canAliceWin(self, n: int) -> bool:
        for i in range(10,0,-1):
            if i<=n:
                n=n-i
            else:
                if (i+1)%2==0:
                    return True
                else:
                    return False
            i-=1