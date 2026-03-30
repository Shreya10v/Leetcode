class Solution:
    def trailingZeroes(self, n: int) -> int:
        c = 0
        d = 5
        
        while n // d > 0:
            c += n // d
            d *= 5
            
        return c
