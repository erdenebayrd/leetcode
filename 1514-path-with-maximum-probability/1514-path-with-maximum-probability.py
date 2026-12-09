import heapq
from collections import defaultdict

class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succ_prob: list[float], start_node: int, end_node: int) -> float:
        # time: O(V log E) V is number of nodes, E is number of edges
        # space: O(V + E)
        # method: Dijkstra

        adj = defaultdict(list)
        for i in range(len(edges)):
            u, v = edges[i]
            w = succ_prob[i]
            adj[u].append((v, w))
            adj[v].append((u, w))
        
        dist = [0] * n
        dist[start_node] = 1
        max_heap = []
        heapq.heappush(max_heap, (-dist[start_node], start_node))

        while max_heap:
            _, node = heapq.heappop(max_heap)
            for neighbor, weight in adj[node]:
                if dist[neighbor] < dist[node] * weight:
                    dist[neighbor] = dist[node] * weight
                    heapq.heappush(max_heap, (-dist[neighbor], neighbor))
        
        return dist[end_node]