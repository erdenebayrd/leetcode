class DSU:
    def __init__(self):
        self.parents = {}
        self.rank = {}
    
    def find_parent(self, node):
        if node not in self.parents:
            self.parents[node] = node
        
        if node == self.parents[node]:
            return node
        
        self.parents[node] = self.find_parent(self.parents[node])
        return self.parents[node]
    
    def connect(self, node_u, node_v):
        parent_u = self.find_parent(node_u)
        parent_v = self.find_parent(node_v)
        if parent_u == parent_v:
            return
        
        if parent_u not in self.rank:
            self.rank[parent_u] = 0
        
        if parent_v not in self.rank:
            self.rank[parent_v] = 0
        
        if self.rank[parent_u] < self.rank[parent_v]:
            self.parents[parent_u] = parent_v
        elif self.rank[parent_u] > self.rank[parent_v]:
            self.parents[parent_v] = parent_u
        else:
            self.rank[parent_v] += 1
            self.parents[parent_u] = parent_v

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        # time: O(len(requests) * len(restrictions))
        # space: O(n)
        # method: DSU
        dsu = DSU()
        result = []
        for u, v in requests:
            parent_u = dsu.find_parent(u)
            parent_v = dsu.find_parent(v)
            for x, y in restrictions:
                parent_x = dsu.find_parent(x)
                parent_y = dsu.find_parent(y)
                if (parent_u == parent_x and parent_v == parent_y) or (parent_u == parent_y and parent_v == parent_x):
                    result.append(False)
                    break
            else:
                result.append(True)
                dsu.connect(parent_u, parent_v)

        return result