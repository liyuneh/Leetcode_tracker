class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        updated = nums.copy()
        n = len(nums)
        while k > 0:
            for i in range(n):
                if i > 0 and nums[i] > nums[i - 1]:
                    updated[i] += 1
                if i < n - 1 and nums[i] <= nums[i + 1]:
                    updated[i] -= 1
            nums = updated.copy()
            k -= 1
        # print(updated)
        return updated