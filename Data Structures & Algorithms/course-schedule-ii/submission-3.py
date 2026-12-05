class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dep_dict=defaultdict(list)
        for crs, dep in prerequisites:
            dep_dict[crs].append(dep)
        main_path = []
        seen = set()
        memo = {}
        def dfs(course):
            if course in seen:
                return False
            if course in memo:
                return memo[course]
            if course not in dep_dict:
                main_path.append(course)
                memo[course] = True
                return memo[course]
            seen.add(course)
            for each_dep in dep_dict[course]:
                if not dfs(each_dep):
                    memo[course] = False
                    return False
            main_path.append(course)
            seen.remove(course)
            memo[course] = True
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []
        return main_path

        