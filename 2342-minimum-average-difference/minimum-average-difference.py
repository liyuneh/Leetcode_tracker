class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pref = []
        prefs = 0
        for c in nums:
            prefs += c
            pref.append(prefs)
        n = len(nums)
        # print(pref)
        ans = float('inf')
        last = pref[-1]
        needed = -1
        for i in range(len(pref) - 1 ):
            a = pref[i] // ( i + 1)
            b = (last - pref[i]) // (n - i - 1)
            x = abs(a - b)
            # print(x, pref[i], i)
            if ans > x:
                needed = i
                ans = min(ans, x)
        if pref[-1] // len(nums) < ans:
            needed = len(nums) - 1
        # print(needed)
        # print(ans)
        return needed