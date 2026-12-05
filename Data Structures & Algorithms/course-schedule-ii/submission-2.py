from functools import lru_cache
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dep_dict=defaultdict(list)
        for crs, dep in prerequisites:
            dep_dict[crs].append(dep)
        main_path = []
        seen = set()
        @lru_cache(maxsize=None)
        def dfs(course):
            if course in seen:
                return False
            if course not in dep_dict:
                main_path.append(course)
                return True
            seen.add(course)
            for each_dep in dep_dict[course]:
                if not dfs(each_dep):
                    return False
            main_path.append(course)
            seen.remove(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []
        return main_path

        