from collections import defaultdict
import string
class Solution:
    def findOrder(self, words: list[str]) -> str:
        # code here
        adj = defaultdict(set)
        inorder = defaultdict(int)
        for word in words:
            for ch in word:
                inorder[ch] = 0
        for i in range(1, len(words)):
            prev = words[i - 1]
            curr = words[i]
            p = 0
            c = 0
            for _ in range(min(len(prev), len(curr))):
                # print(prev[p],)
                if prev[p] == curr[c]:
                    p += 1 
                    c += 1
                else:
                    if curr[c] not in adj[prev[p]]:
                        adj[prev[p]].add(curr[c])
                        inorder[curr[c]] += 1
                    break
            i = 0
            j = 0
            flag = True
            for _ in range(min(len(prev), len(curr))):
                # print(prev[p],)
                if prev[i] == curr[j]:
                    i += 1 
                    j += 1
                else:
                    flag = False
            if len(curr) < len(prev) and flag:
                return ""
        queue = deque([])

        for ch in inorder:
            if inorder[ch] == 0:
                queue.append(ch)
        ans = ""
        while queue:
            ch = queue.popleft()
            ans += ch
            for nnode in adj[ch]:
                inorder[nnode] -= 1
                if inorder[nnode] == 0:
                    queue.append(nnode)
        # print(adj, inorder)
        if len(ans) != len(inorder):
            return ""
        return ans