class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        ans = sorted([a,b,c])
        # print(ans)
        if ans[0] + ans[1] > ans[2]:
            return ans[2] - ans[0]
        
        return  ans[1]