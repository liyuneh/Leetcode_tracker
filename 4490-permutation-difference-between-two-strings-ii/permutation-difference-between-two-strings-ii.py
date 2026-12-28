class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        freq = defaultdict(list)
        freq1 = defaultdict(list)

        for i, c in enumerate(s):
            freq[c].append(i)
        for i , c in enumerate(t):
            freq1[c].append(i)
        ans = 0
        for key, val in freq.items():
            a, b = val, freq1[key]
            for i in range(len(val)):
                ans += abs(a[i] - b[i])
        # print(ans)
        return ans