class Solution:
    def reverseWords(self, s: str) -> str:
        l1=s.split()
        l1=l1[::-1]
        s=" ".join(l1)
        return s

