from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], before_items: list[list[int]]) -> list[int]:
        
        groups = group[:]
        current = 0
        node_groups = defaultdict(list)
        
        for node in range(n):
            if group[node] == -1:
                groups[node] = m + current
                current += 1
            node_groups[groups[node]].append(node)

        node_relations = defaultdict(list)
        group_relations = defaultdict(list)

        for node in range(n):
            for before_item in before_items[node]:
                if groups[before_item] == groups[node]: # node level relations inside same group
                    node_relations[before_item].append(node)
                else: # group level relations
                    before_group = groups[before_item]
                    node_group = groups[node]
                    group_relations[before_group].append(node_group)
        
        def rearrange(nodes: list, relations: defaultdict) -> list:
            if not relations:
                return nodes
            
            indegree = defaultdict(int)
            for node in relations:
                for child in relations[node]:
                    indegree[child] += 1
            
            queue = deque()
            for node in relations:
                if node not in indegree: # 0 indegree node
                    queue.append(node)
            
            result = []
            while queue:
                node = queue.popleft()
                result.append(node)
                for child in relations[node]:
                    indegree[child] -= 1
                    if indegree[child] == 0:
                        queue.append(child)

            for node in relations:
                if indegree[node] != 0:
                    return []
                
            return result

        for current_group in node_groups:
            nodes = node_groups[current_group]
            relations = defaultdict(list)
            for node in nodes:
                relations[node].extend(node_relations[node])
            
            node_groups[current_group] = rearrange(nodes, relations)
            if not node_groups[current_group]:
                return []
        
        arranged_groups = rearrange(group_relations.keys(), group_relations)
        seen_groups = set(arranged_groups)

        if not arranged_groups and group_relations:
            return []

        result = []
        for current_group in arranged_groups:
            result.extend(node_groups[current_group])
        
        for current_group in node_groups:
            if current_group in seen_groups:
                continue
            result.extend(node_groups[current_group])

        return result