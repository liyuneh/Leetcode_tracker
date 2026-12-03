class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = defaultdict(list)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        for item in range(n):
            for prev in beforeItems[item]:

                if group[prev] == group[item]:
                    item_graph[prev].append(item)
                    item_indegree[item] += 1

                else:
                    group_graph[group[prev]].append(group[item])
                    group_indegree[group[item]] += 1

        group_order = self.topoSort(
            group_graph, group_indegree, list(range(m))
        )

        if len(group_order) != m:
            return []

        group_items = [[] for _ in range(m)]

        for item in range(n):
            group_items[group[item]].append(item)

        answer = []

        for g in group_order:
            items = group_items[g]

            item_order = self.topoSort(
                item_graph, item_indegree, items
            )

            if len(item_order) != len(items):
                return []

            answer.extend(item_order)

        return answer

    def topoSort(self, graph, indegree, nodes):

        queue = deque()

        for node in nodes:
            if indegree[node] == 0:
                queue.append(node)

        result = []

        while queue:
            node = queue.popleft()
            result.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        if len(result) != len(nodes):
            return []

        return result