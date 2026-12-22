class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build adj list
        adj = {i: [] for i in range(numCourses)}
        for (course, prerequisite) in prerequisites:
            adj[course].append(prerequisite)

        visit = set()
        path = set()

        def dfs(course) -> bool:
            if course in path:
                return True

            if course in visit:
                return False

            path.add(course)

            for dependency in adj[course]:
                if dfs(dependency):
                    return True

            path.remove(course)
            visit.add(course)
            return False     

        # dfs for each course
        for course in adj:
            if dfs(course):
                return False

        return True

    