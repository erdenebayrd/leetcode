from collections import defaultdict, deque

class Solution:
    def checkIfPrerequisite(self, num_courses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        # time: O(V * E)
        # space: O(V ^ 2)
        # method: brute force
        adj = defaultdict(list)
        indegree = defaultdict(int)
        parents = defaultdict(set)
        for u, v in prerequisites:
            adj[u].append(v)
            indegree[v] += 1

        queue = deque()
        for i in range(num_courses):
            if indegree[i] == 0:
                queue.append(i)
        
        while queue:
            node = queue.popleft()
            for kid in adj[node]:
                parents[kid] |= parents[node] | {node}
                indegree[kid] -= 1
                if indegree[kid] == 0:
                    queue.append(kid)
        
        result = []
        for u, v in queries:
            result.append(u in parents[v])
        return result