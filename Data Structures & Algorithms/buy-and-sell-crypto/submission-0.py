class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mipri=float('inf')
        mapro=float('-inf')
        for price in prices:
            mipri=min(price,mipri)
            profit=price-mipri
            mapro=max(profit,mapro)
        return mapro