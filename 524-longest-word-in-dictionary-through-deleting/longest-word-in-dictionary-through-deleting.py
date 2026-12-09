class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        def sub(s,ans):
            if len(ans) > len(s):
                return False
            l,r = 0,0
            while l < len(ans) and r < len(s):
                if ans[l] == s[r]:
                    l+= 1
                r += 1
            return l == len(ans)
            
        dictionary.sort()
        ans = []
        for i in range(len(dictionary) - 1,-1, -1):
            if sub(s,dictionary[i]):
                ans.append(dictionary[i])
        if not ans:
            return ""
        answer = 0
        for i in range(len(ans)):
            answer = max(answer, len(ans[i]))
        ans.sort()
        needed = ans[-1]
        for i in range(len(ans)):
            if len(ans[i]) == answer and needed > ans[i]:
                needed = ans[i]
        # print(needed)
        return needed