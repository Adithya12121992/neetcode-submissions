class TreeNode:
    def __init__(self, val=None):
        self.val = val
        self.isleaf = False
        self.children = {}
class WordDictionary:

    def __init__(self):
        self.node = TreeNode()

    def addWord(self, word: str) -> None:
        root = self.node
        for ch in word:
            if ch not in root.children:
                root.children[ch] = TreeNode(ch)
            root = root.children[ch]
        root.isleaf = True

    def search(self, word: str) -> bool:
        root1 = self.node
        def dfs(i, root):
            if i == len(word):
                return root.isleaf
            if word[i] != '.':
                if word[i] in root.children:
                    root2 = root.children[word[i]]
                    if not dfs(i+1, root2):
                        return False
                else:
                    return False
            elif word[i] == '.':
                if not root.children:
                    return False
                found = False
                for each_child in root.children.values():
                    if dfs(i+1, each_child):
                        found = True
                        break
                return found
            return True
        return dfs(0, root1)

        
