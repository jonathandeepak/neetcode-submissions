class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0

        for i in range(len(prices)):
            buy = prices[i]
            j = len(prices) -1
            for j in range(i+1, len(prices)):
                sell = prices[j]
                temp = sell - buy
                if temp > ans:
                    ans = temp
                else:
                    continue
        return ans
            

        