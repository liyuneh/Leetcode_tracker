class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        if len(count) <= k:
            return 0
        ans = sorted(count.items())
        ans.sort(key=lambda x:-x[1])
        cnt = 0
        for i in range(k):
            cnt += ans[i][1]
        # print(len(s) - cnt)
        return len(s) - cnt