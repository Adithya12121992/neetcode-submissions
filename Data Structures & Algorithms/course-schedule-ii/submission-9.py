class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = defaultdict(list)
        for crs, dep in prerequisites:
            adj_list[crs].append(dep)
        course_path = []
        seen = set()
        memo = {}
        def dfs(course):
            if course in seen:
                return []
            if course in memo:
                return memo[course]
            if course not in adj_list:
                course_path.append(course)
                memo[course] = True
                return True
            seen.add(course)
            for each_dep in adj_list[course]:
                if not dfs(each_dep):
                    memo[course] = False
                    return False
            seen.remove(course)
            course_path.append(course)
            memo[course] = True
            return True
        for course in range(numCourses):
            if not dfs(course):
                return []
        return course_path