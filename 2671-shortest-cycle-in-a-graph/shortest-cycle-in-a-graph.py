
from collections import deque

class Solution:
    def findShortestCycle(self, n: int, edges: list[list[int]]) -> int:

        graph = [[] for _ in range(n)]
        indegree = [0] * n

        
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            indegree[u] += 1
            indegree[v] += 1

        
        q = deque()

        for i in range(n):
            if indegree[i] <= 1:
                q.append(i)

        removed = [False] * n

        while q:
            node = q.popleft()

            if removed[node]:
                continue

            removed[node] = True

            for ne in graph[node]:
                if not removed[ne]:
                    indegree[ne] -= 1

                    if indegree[ne] == 1:
                        q.append(ne)

        ans = float('inf')

        for start in range(n):

            if removed[start]:
                continue

            dist = [-1] * n
            parent = [-1] * n

            q = deque([start])
            dist[start] = 0

            while q:
                node = q.popleft()

                for ne in graph[node]:

                    if removed[ne]:
                        continue

                    if dist[ne] == -1:
                        dist[ne] = dist[node] + 1
                        parent[ne] = node
                        q.append(ne)

                    elif parent[node] != ne:
                        cycle_length = dist[node] + dist[ne] + 1
                        ans = min(ans, cycle_length)

        return -1 if ans == float('inf') else ans
