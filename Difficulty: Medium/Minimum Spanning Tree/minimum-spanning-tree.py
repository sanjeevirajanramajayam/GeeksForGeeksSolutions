class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        heap = [(0, 0)]
        # adjList = [[] for i in range(len(adj))]
        ans = 0
        visited = set()
        while heap:
            dist, node = heapq.heappop(heap)
            if node in visited:
                continue
            ans += dist
            visited.add(node)
            for nnode, wt in adj[node]:
                if nnode not in visited:
                    heapq.heappush(heap, (wt, nnode))
            # print(heap, ans)
        return ans