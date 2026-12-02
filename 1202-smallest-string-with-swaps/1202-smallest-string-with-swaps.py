from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # time: O(V + E + k) V is len of s, E is len of pairs, k is number of uniq chars of s
        # space: O(V)
        # method: BFS + count sort
        n = len(s)
        adj = {}
        for u, v in pairs:
            if u not in adj:
                adj[u] = []
            if v not in adj:
                adj[v] = []
            
            adj[u].append(v)
            adj[v].append(u)
        
        components = [-1] * n
        seen = set()

        def bfs(node: int, value: int) -> None:
            queue = deque()
            queue.append(node)
            seen.add(node)

            while queue:
                node = queue.popleft()
                components[node] = value
                if node not in adj:
                    continue
                for neighbor in adj[node]:
                    if neighbor in seen:
                        continue
                    seen.add(neighbor)
                    queue.append(neighbor)
        
        chars = {}
        value = -1
        for i in range(n):
            ch = s[i]
            if ch not in chars:
                chars[ch] = []
            chars[ch].append(i)

            if i not in seen:
                value += 1
                bfs(i, value)
        
        groups = [[] for _ in range(n)]
        for i in range(n - 1, -1, -1):
            groups[components[i]].append(i)
        
        result = [''] * n
        for ascii_value in range(ord('a'), ord('z') + 1):
            ch = chr(ascii_value)
            if ch not in chars:
                continue
            for index in chars[ch]:
                result[groups[components[index]].pop()] = ch
        
        return "".join(result)