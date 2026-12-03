
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                if group[i] == group[prev]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        # Sort groups
        group_order = topo(group_graph, group_indegree, m)

        if not group_order:
            return []

        # Sort items
        item_order = topo(item_graph, item_indegree, n)

        if not item_order:
            return []

        # Collect items by group
        groups = defaultdict(list)

        for item in item_order:
            groups[group[item]].append(item)

        # Build final answer
        ans = []

        for g in group_order:
            ans.extend(groups[g])

        return ans
