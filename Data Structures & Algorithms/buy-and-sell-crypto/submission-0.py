class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy time
        r= 1 # sell time
        max_profit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit , profit)
            else:
                l = r # move buy time
            
            r +=1

        return max_profit


        
        