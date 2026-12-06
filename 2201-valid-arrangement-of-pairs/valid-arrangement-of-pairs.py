
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:

        graph = {}
        indegree = {}
        outdegree = {}

        for u, v in pairs:
            if u not in graph:
                graph[u] = []

            graph[u].append(v)

            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree.get(node, 0) == 1:
                start = node
                break

        path = []

        def dfs(node):
            while graph.get(node):
                next_node = graph[node].pop()
                dfs(next_node)

            path.append(node)

        dfs(start)

        path.reverse()

        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
