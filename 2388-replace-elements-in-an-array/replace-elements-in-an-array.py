class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic = {}
        values = {}
        for i,n in enumerate(nums):
            dic [i + 1] =  n
            values[n] = i + 1
        # print(values, dic)
        for old , new in operations:
            dic[values[old]] = new
            values[new] = values[old]
        # print(dic)
        ans = []
        for key, val in dic.items():
            ans.append(val)
        # print(ans)
        return ans