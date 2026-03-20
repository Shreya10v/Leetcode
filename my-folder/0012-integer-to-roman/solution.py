class Solution:
    def intToRoman(self, num: int) -> str:
        roman=[(1,'I'),(4,'IV'),(5,'V'),(9,'IX'),(10,'X'),
            (40,'XL'),(50,'L'),(90,'XC'),(100,'C'),(400,'CD'),
            (500,'D'),(900,'CM'),(1000,'M')]
        roman.sort(reverse=True)
        res=''
        for i in roman:
            while num>=i[0]:
                num-=i[0]
                res+=i[1]
        return res

























        '''
        while num>0:
            if num-max(roman.keys())>=0 :
                num=num-max(roman.keys())
                res+=roman[max(roman.keys())]
                print(res)
            else:
                del roman[max(roman.keys())]
        return res
'''
            
