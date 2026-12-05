class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dep_dict = defaultdict(list)
        for crs, dep in prerequisites:
            dep_dict[crs].append(dep)
        
        seen = set()
        def dfs(course):
            if course in seen:
                return False
            if course not in dep_dict:
                return True
            seen.add(course)
            for each_dep in dep_dict[course]:
                if not dfs(each_dep):
                    return False
            del dep_dict[course]
            seen.remove(course)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
