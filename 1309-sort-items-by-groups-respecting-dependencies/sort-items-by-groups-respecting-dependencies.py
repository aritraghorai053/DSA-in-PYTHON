class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting using BFS
        def topo(graph, indegree):
            q = deque()

            for i in range(len(graph)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == len(graph) else []

        # Sort groups
        group_order = topo(group_graph, group_indegree)

        if not group_order:
            return []

        # Sort items
        item_order = topo(item_graph, item_indegree)

        if not item_order:
            return []

        # Collect items group-wise
        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Build final answer
        ans = []

        for g in group_order:
            ans.extend(grouped_items[g])

        return ans
