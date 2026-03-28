class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort(key=len)
        strs=[list(word) for word in strs]
        res=''
        n=len(strs[0])
        m=len(strs)
        for i in range(n):
            for j in range(1,m):
                if strs[0][i]!=strs[j][i]:
                    return res               
            res+=strs[0][i]
        return res


        

        
