class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        low,high=0,k-1
        c=0
        n=len(s)

        for i in range(k):
            if self.isVowel(s[i]):
                c+=1

        res=c

        while high<n-1:

            high+=1
            if high==n:
                break

            if self.isVowel(s[high]):
                c+=1

            if self.isVowel(s[low]):
                c-=1

            low+=1
            res=max(res,c)

        return res


    def isVowel(self,ch):
        return 'a'==ch or 'e'==ch or 'i'==ch or 'o'==ch or 'u'==ch
        