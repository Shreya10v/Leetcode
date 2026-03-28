class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=int("".join(map(str,digits)))
        n+=1
        digits=list(map(int,str(n)))
        return digits
