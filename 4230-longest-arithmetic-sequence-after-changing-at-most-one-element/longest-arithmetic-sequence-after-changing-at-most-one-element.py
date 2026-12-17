class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff = [nums[i] - nums[i - 1] for i in range(1, n)]
        m = len(diff)

        left = []
        start = 0

        for i in range(1, m + 1):
            if i == m or diff[i] != diff[start]:
                left.append((i - start + 1, start, i, diff[start]))
                start = i

        mx = max(cnt for cnt, a, b, c in left)

        pref = [1] * m
        suff = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                pref[i] = pref[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = mx

        for i in range(n):
            l = pref[i - 2] if i >= 2 else 0
            r = suff[i + 1] if i + 1 < m else 0

            if i >= 1:
                ans = max(ans, l + 2)

            if i < n - 1:
                ans = max(ans, r + 2)

            if 0 < i < n - 1:
                d = nums[i + 1] - nums[i - 1]

                if d % 2 == 0:
                    d //= 2

                    if l > 0 and diff[i - 2] != d:
                        l = 0

                    if r > 0 and diff[i + 1] != d:
                        r = 0

                    ans = max(ans, l + r + 3)

        return min(ans, n)