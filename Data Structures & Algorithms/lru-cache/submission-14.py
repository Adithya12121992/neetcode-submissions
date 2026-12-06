class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.left = ListNode(None, None)
        self.right = ListNode(None, None)
        self.left.next = self.right
        self.right.prev = self.left
        self.capacity = capacity
        self.lru_cache = {}

    def _insert(self, key, val):
        if key not in self.lru_cache:
            new_node = ListNode(key, val)
            prev = self.left.next
            self.left.next = new_node
            new_node.next = prev
            prev.prev = new_node
            new_node.prev = self.left
            self.lru_cache[key] = new_node
            # the new node is added next to the left here 
            if len(self.lru_cache) > self.capacity:
                self._remove()
        else:
            node = self.lru_cache[key]
            prev_node = node.prev
            next_node = node.next
            prev_node.next = next_node
            next_node.prev = prev_node

            left_next = self.left.next

            self.left.next = node
            node.prev = self.left
            node.next = left_next
            left_next.prev = node
            node.val = val
            self.lru_cache[key] = node
            

    def _remove(self):
        node_to_remove = self.right.prev
        temp_node = self.right.prev.prev
        temp_node.next = self.right
        self.right.prev = temp_node

        del self.lru_cache[node_to_remove.key]
        del node_to_remove


    def get(self, key: int) -> int:
        if key not in self.lru_cache:
            return -1
        else:
            val = self.lru_cache[key].val
            self._insert(key, val)
            return val

    def put(self, key: int, value: int) -> None:
        self._insert(key, value)
        
