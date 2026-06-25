class Solution:
    def totalFruit(self, f: List[int]) -> int:
        n=len(f)
        low=0
        res=0
        freq={}
        for high in range(n):
            freq[f[high]]=freq.get(f[high],0)+1
            while len(freq)>2:
                freq[f[low]]-=1
                if freq[f[low]]==0:
                    del freq[f[low]]
                low+=1
            l=high-low+1
            res=max(res,l)
            high+=1
        return res

        