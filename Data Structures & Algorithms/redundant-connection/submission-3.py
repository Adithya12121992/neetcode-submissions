class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj_list = defaultdict(list)
        visited = set()

        for parent, edge in edges:
            adj_list[parent].append(edge)
            adj_list[edge].append(parent)
        # we have our full dependency matrix
        edge_index = {}
        for i, (a, b) in enumerate(edges):
            edge_index[(min(a, b), max(a, b))] = i
        answer_idx = -1
        # now traverse through dep matrix to find the back edge
        # back edge is the first path where the current node is duplicate or already in visited and its parent 
        def dfs(curr_node, parent_node, path):
            nonlocal answer_idx
            if answer_idx != -1:
                return
            if curr_node in visited:
                start = path.index(curr_node)
                cycle_nodes = path[start:]
                cycle_nodes.append(curr_node)
                for i in range(len(cycle_nodes) - 1):
                    a, b = cycle_nodes[i], cycle_nodes[i + 1]
                    key = (min(a, b), max(a, b))
                    answer_idx = max(answer_idx, edge_index[key])
                return
            visited.add(curr_node)
            path.append(curr_node)
            for child in adj_list[curr_node]:
                if child!=parent_node:
                    dfs(child, curr_node, path)
            path.pop()
        dfs(edges[0][0], None, [])
        return edges[answer_idx]


