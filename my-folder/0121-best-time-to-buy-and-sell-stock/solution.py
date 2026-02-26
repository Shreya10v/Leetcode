class Solution(object):
    def maxProfit(self, prices):
        min=prices[0]
        profit=0
        n=len(prices)
        for i in range(n):
            if min>prices[i]:
                min=prices[i]
            elif profit<prices[i]-min:
                profit=prices[i]-min
        return profit

        
