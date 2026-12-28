import re
class Solution:
    def simplifyPath(self, path: str) -> str:
        shrinked_path = []
        for elem in path.split('/'):
            if elem in [None , "", " "]:
                continue
            shrinked_path.append(elem)
        j = 0
        for i in range(len(shrinked_path)):
            if shrinked_path[i] == '.':
                continue
            elif shrinked_path[i]=='..':
                if j >0:
                    j-=1
                continue
            else:
                shrinked_path[j] = shrinked_path[i]
                j+=1
        return "/"+"/".join(shrinked_path[:j])
        