class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        return math.ceil(n / 2)