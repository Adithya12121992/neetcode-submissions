"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned_graph = {}
        if not node:
            return
        queue = deque([node])
        while queue:
            popped_node = queue.popleft()
            print(popped_node.val)
            if popped_node.val not in cloned_graph:
                cloned_graph[popped_node.val] = Node(popped_node.val)
            for nei in popped_node.neighbors:
                if nei.val not in cloned_graph:
                    cloned_graph[nei.val] = Node(nei.val)
                    queue.append(nei)
                cloned_graph[popped_node.val].neighbors.append(cloned_graph[nei.val])
        return cloned_graph[node.val]