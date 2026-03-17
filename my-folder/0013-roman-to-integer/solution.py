class Solution:
    def romanToInt(self, s: str) -> int:
        n=len(s)
        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        res=roman[s[n-1]]
        for i in range(n-2,-1,-1):
            print(res,roman[s[i]])
            if roman[s[i]]<roman[s[i+1]]:
                res-=roman[s[i]]
            else:
                res+=roman[s[i]]
        return res

