class Solution:
    def countSCC(self, adj):
        # code here
        visited = set()
        adj2 = [[] for i in range(len(adj))]
        stack = []
        def dfs(node, adj):
            if node in visited:
                return 
            visited.add(node)
            for nnode in adj[node]:
                dfs(nnode, adj)
            stack.append(node)

        for i in range(len(adj)):
            if i not in visited:
                dfs(i, adj)
        # stack = stack[::-1]
        # print(stack)
        # return 2
        def dfs2(node):
            visited.add(node)
        
            for nnode in adj2[node]:
                if nnode not in visited:
                    dfs2(nnode)
        for i in range(len(adj)):
            for j in adj[i]:
              adj2[j].append(i)
        visited = set()
        cnt = 0
        stack2 = stack[:]
        while stack2:
            node = stack2.pop()
            if node in visited:
                continue 
            dfs2(node)
            cnt += 1 
        return cnt