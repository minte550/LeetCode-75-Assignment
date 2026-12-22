from collections import defaultdict


class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        graph = defaultdict(dict)
        for (a, b), v in zip(equations, values):
            graph[a][b] = v
            graph[b][a] = 1 / v

        def dfs(cur, target, visited):
            if cur == target:
                return 1.0
            visited.add(cur)
            for nxt, weight in graph[cur].items():
                if nxt not in visited:
                    result = dfs(nxt, target, visited)
                    if result != -1.0:
                        return weight * result
            return -1.0

        res = []
        for a, b in queries:
            if a not in graph or b not in graph:
                res.append(-1.0)
            else:
                res.append(dfs(a, b, set()))
        return res
