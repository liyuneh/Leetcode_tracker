class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = defaultdict(int)
        for c in arr:
            freq[c] += 1

        ans = []
        for key, val in freq.items():
            if val == 1:
                ans.append(key)
        # print(ans)
        if k > len(ans):
            return ""
        return ans[k-1]