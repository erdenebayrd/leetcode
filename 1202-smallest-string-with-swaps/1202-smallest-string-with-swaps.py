from collections import deque

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # time: O(V + E + k) V is len of s, E is len of pairs, k is number of uniq chars of s
        # space: O(V)
        # method: BFS + count sort
        n = len(s)
        adj = defaultdict(list)
        for u, v in pairs:
            adj[u].append(v)
            adj[v].append(u)
        
        components = [-1] * n

        def bfs(node: int, value: int) -> None:
            queue = deque()
            queue.append(node)

            while queue:
                node = queue.popleft()
                components[node] = value
                for neighbor in adj[node]:
                    if components[neighbor] != -1:
                        continue
                    components[neighbor] = value
                    queue.append(neighbor)
        
        chars = defaultdict(list)
        value = -1
        for i in range(n):
            ch = s[i]
            chars[ch].append(i)

            if components[i] == -1:
                value += 1
                bfs(i, value)
        
        groups = [[] for _ in range(n)]
        for i in range(n - 1, -1, -1):
            groups[components[i]].append(i)
        
        result = [''] * n
        for ascii_value in range(ord('a'), ord('z') + 1):
            ch = chr(ascii_value)
            for index in chars[ch]:
                result[groups[components[index]].pop()] = ch
        
        return "".join(result)