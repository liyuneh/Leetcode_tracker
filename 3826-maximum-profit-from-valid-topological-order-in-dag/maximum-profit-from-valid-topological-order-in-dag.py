class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        nodes = [(1 << i, pre[i], score[i]) for i in range(n)]

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask, ans in enumerate(dp):
            if ans == -1:
                continue

            pos = mask.bit_count() + 1

            for bit, need, val in nodes:
                if mask & bit or mask & need != need:
                    continue

                new_mask = mask | bit
                candidate = ans + (pos * val)

                if candidate > dp[new_mask]:
                    dp[new_mask] = candidate

        return dp[-1]