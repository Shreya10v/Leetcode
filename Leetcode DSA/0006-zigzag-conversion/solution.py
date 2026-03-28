class Solution:
    def convert(self, s: str, num: int) -> str:
        if num==1 or num>=len(s):
            return s
            
        r=[[]for _ in range(num)]
        i,j=0,1
        for char in s:
            r[i].append(char)
            if i==0:
                j=1
            elif i==num-1:
                j=-1
            i+=j

        for i in range(num):
            r[i]=''.join(r[i])

        return ''.join(r)
            
                

        
