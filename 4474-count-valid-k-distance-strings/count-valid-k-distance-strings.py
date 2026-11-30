class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        ans = 1
        orig = k
        while k > 0:
            ans = (ans * 26)
            ans = ans % (10 ** 9 + 7)
            k -= 1
        # print(ans)
        n -= orig
        # print(n)
        while  n > 0:
            ans = (ans * 25) 
            ans = ans % (10 ** 9 + 7)
            # print(ans)
            n -= 1
        # print(ans)
        return  ans