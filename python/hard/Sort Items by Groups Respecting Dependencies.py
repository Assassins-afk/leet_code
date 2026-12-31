class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1 Изолируем элементы без группы
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        # 2 Строим графы
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(set)
        group_indegree = [0] * m
        
        for v in range(n):
            for u in beforeItems[v]:
                item_graph[u].append(v)
                item_indegree[v] += 1
                
                if group[u] != group[v]:
                    if group[v] not in group_graph[group[u]]:
                        group_graph[group[u]].add(group[v])
                        group_indegree[group[v]] += 1
                    
        # 3 Топологическая сортировка (с копированием indegree)
        def topological_sort(graph, indegree, nodes):
            indegree_copy = indegree.copy() # ВАЖНО: копируем, чтобы не портить оригинал
            queue = deque([node for node in nodes if indegree_copy[node] == 0])
            sorted_order = []
            
            while queue:
                curr = queue.popleft()
                sorted_order.append(curr)
                
                for neighbor in graph[curr]:
                    indegree_copy[neighbor] -= 1
                    if indegree_copy[neighbor] == 0:
                        queue.append(neighbor)
                        
            return sorted_order if len(sorted_order) == len(nodes) else []

        # 4 Сортируем группы
        all_groups = list(range(m))
        sorted_groups = topological_sort(group_graph, group_indegree, all_groups)
        if not sorted_groups:
            return []
            
        # 5 Сортируем элементы внутри каждой группы
        group_to_items = defaultdict(list)
        for i in range(n):
            group_to_items[group[i]].append(i)
            
        res = []
        for g in sorted_groups:
            items_in_group = group_to_items[g]
            
            # Создаем локальный граф и indegree только для элементов этой группы
            local_graph = defaultdict(list)
            local_indegree = {item: 0 for item in items_in_group}
            
            for v in items_in_group:
                for u in beforeItems[v]:
                    if group[u] == g: 
                        local_graph[u].append(v)
                        local_indegree[v] += 1
            
            # Сортируем элементы внутри группы
            sorted_items = topological_sort(local_graph, local_indegree, items_in_group)
            
            if len(sorted_items) != len(items_in_group):
                return []
                
            res.extend(sorted_items)
            
        return res