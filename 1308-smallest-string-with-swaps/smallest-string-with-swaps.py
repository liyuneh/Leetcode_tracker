class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        k = sorted(s)
        parent = list(range(len(s)))
        size = [1] * len(s)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        def union(x, y):
            a, b = find(x), find(y)
            if a == b:
                return 
            if size[a] < size[b]:
                a, b = b , a
            parent[b] = a
            size[a] += size[b]
        

        for u , v in pairs:
            union(u, v)
        
        group = defaultdict(list)
        new = defaultdict(list)
        for i in range(len(s)):
            root = find(i)
            group[root].append(i)
            new[root].append(i)
        for key , val in new.items():
            for i in range(len(val)):
                val[i] = s[val[i]]
            val.sort()
        ans = [""]* len(s)
        for key,val in group.items():
            val.sort()
            for i in range(len(val)):
                ans[val[i]] = new[key][i] 
        return ''.join(ans)