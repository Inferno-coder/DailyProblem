
class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)

        rev = [[] for _ in range(V)]

        # Reverse the graph
        for u in range(V):
            for v in adj[u]:
                rev[v].append(u)

        ans = []

        for i in range(V):
            visited = [False] * V

            def dfs(node):
                visited[node] = True

                for nei in rev[node]:
                    if not visited[nei]:
                        dfs(nei)

            dfs(i)

            ancestors = [
                j for j in range(V)
                if visited[j] and j != i
            ]

            ans.append(ancestors)

        return ans
