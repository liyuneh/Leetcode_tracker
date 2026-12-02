class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        parent = list(range(26))
        size = [1] * 26

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(x, y):
            a, b = find(x), find(y)
            if a == b:
                return 
            if a < b:
                parent[b] = a
            else:
                parent[a] = b
        
        for i in range(len(s1)):
            a, b = ord(s1[i]) - ord('a') , ord(s2[i]) - ord('a')
            union(a, b)
        ans = []
        for i in range(len(baseStr)):
            x = find(ord(baseStr[i]) - ord('a'))
            ans.append(chr(97 + x ))

        return ''.join(ans)