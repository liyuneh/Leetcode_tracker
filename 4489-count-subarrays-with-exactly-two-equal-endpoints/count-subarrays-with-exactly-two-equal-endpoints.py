class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        freq = defaultdict(int)
        ans = 0
        for c in nums:
            if c in freq:
                ans += 1
            else:
                freq[c] += 1
        # print(ans)
        return ans