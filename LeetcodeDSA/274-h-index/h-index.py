class Solution:
    def hIndex(self, cit: list[int]) -> int:
        cit.sort()
        n=len(cit)

        for i in range(n):
            if n-i <= cit[i]:
                return n-i
        return 0