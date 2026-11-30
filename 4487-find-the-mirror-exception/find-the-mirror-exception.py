class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen = set(nums)
        for i in range(len(nums)):
            if int(str(nums[i])[::-1]) not in seen:
                return nums[i]
        return -1