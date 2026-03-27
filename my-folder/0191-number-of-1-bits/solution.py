class Solution:
    def hammingWeight(self, n: int) -> int:
        n=str(bin(n).replace("0b",''))
        c=n.count('1')
        return c

        
