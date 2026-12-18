'''
given: int arr prices price[i] is price of neetcoin on ith day
return max profit
choose not to make any transations

sliding window

if there is lower value then move left window to right
if there is higher value, move right

if lowest value is last in array then 0

'''

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0;
        r = 0;
        max_profit = 0;
        for r in range(len(prices)):
            if(prices[r]<prices[l]):
                while prices[r]<prices[l]:
                    l+=1;


                
            max_profit = max(max_profit,prices[r] - prices[l])
            print(prices[l])
            print(prices[r])
            
        return max_profit



        