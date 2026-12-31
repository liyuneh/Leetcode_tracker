class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        indegree = [0] * (len(edges) + 2)

        for u, v in edges:
            indegree[u] += 1
            indegree[v] += 1
        for i, c in enumerate(indegree):
            if  i != 0 and c == len(edges) :
                return i 