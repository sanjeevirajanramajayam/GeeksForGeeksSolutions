class Solution:
    def articulationPoints(self, V: int, edges: list[list[int]]) -> list[int]:
        # code here
        adjList = [[] for i in range(V)]
        
        for a, b in edges:
            adjList[a].append(b)
            adjList[b].append(a)
            
        visited = set()
        ans = set()
        low = [0 for i in range(V)]
        tin = [0 for i in range(V)]
        timer = 0
        def dfs(node, parent):
            nonlocal timer
            low[node] = tin[node] = timer 
            timer += 1
            children = 0
            for nnode in adjList[node]:
                if nnode == parent:
                    continue
                if nnode not in visited:
                    visited.add(nnode)
                    children += 1
                    dfs(nnode, node)
                    if parent != -1 and low[nnode] >= tin[node]:
                        ans.add(node)
                    low[node] = min(low[node], low[nnode])
                else:
                    low[node] = min(low[node], tin[nnode])
            if parent == -1:
                if children > 1:
                    ans.add(node)
        for i in range(V):
            if i not in visited:
                visited.add(i)
                dfs(i, -1)
        if ans:
            return list(ans)
        return [-1]
            