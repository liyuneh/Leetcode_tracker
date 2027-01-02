class Solution:
    def secondHighest(self, s: str) -> int:
        seen = set()
        for i in range(len(s)):
            if s[i].isdigit():
                seen.add(int(s[i]))
        ans = sorted(seen)
        if len(ans) <= 1:
            return -1
        return ans[-2]
            
