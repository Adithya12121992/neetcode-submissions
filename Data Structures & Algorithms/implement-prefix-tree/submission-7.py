class TreeNode:
    def __init__(self, val=None):
        self.val = val
        self.children = {}
        self.is_leaf = False

class PrefixTree:

    def __init__(self):
        self.trie = TreeNode()

    def insert(self, word: str) -> None:
        root = self.trie
        for ch in word:
            if ch not in root.children:
                new_node = TreeNode(ch)
                root.children[ch] = new_node
            root = root.children[ch]
        root.is_leaf = True

    def search(self, word: str, is_regex = False) -> bool:
        root = self.trie
        for ch in word:
            if ch not in root.children:
                return False
            root = root.children[ch]
        
        return root.is_leaf if not is_regex else True
        
    def startsWith(self, prefix: str) -> bool:
        return self.search(prefix, True)
            