class Solution(object):
    def maxProfit(self, prices):
        buy=prices[0]
        profit=0
        p=[]
        for i in range(len(prices)):
            if buy>prices[i]:
                buy=prices[i]
            elif profit<prices[i]-buy:
                p.append(prices[i]-buy)
                buy=prices[i]
                profit=0
        return sum(p)
        
