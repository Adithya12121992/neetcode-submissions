"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned_graph = {}
        queue = deque([node])
        if not node:
            return None
        while queue:
            print(queue)
            node_to_process = queue.popleft()
            if node_to_process.val not in cloned_graph:
                cloned_graph[node_to_process.val] = Node(node_to_process.val)

            for nei in node_to_process.neighbors:
                if nei.val not in cloned_graph:
                    cloned_graph[nei.val] = Node(nei.val)
                    queue.append(nei)
                cloned_graph[node_to_process.val].neighbors.append(cloned_graph[nei.val])
        return cloned_graph[node.val]