class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        low=0
        n=len(s)
        res=0
        freq={}
        for high in range(n):
            freq[s[high]]=freq.get(s[high],0)+1
            k=high-low+1
            while len(freq)<k:
                freq[s[low]]-=1
                if freq[s[low]]==0:
                    del freq[s[low]]
                low+=1
                k=high-low+1
            l=high-low+1
            res=max(res,l)
        return res



        