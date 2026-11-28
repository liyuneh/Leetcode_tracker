class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        dp = [float('inf')] * n
        dp[src] = 0

        for i in range(k + 1):
            tmpdp = dp.copy()

            for s,d,price in flights:
                if dp[s] == float('inf'):
                    continue
                if dp[s] + price < tmpdp[d]:
                    tmpdp[d] = dp[s] + price
            dp = tmpdp
        # print(dp)
        
        return dp[dst] if dp[dst] != float('inf') else -1