class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build adj list
        adj = {i: [] for i in range(numCourses)}
        for (course, prerequisite) in prerequisites:
            adj[course].append(prerequisite)

        visit = set()
        path = set()
        # dfs for each course
        for course in adj:
            if self.dfs(course, adj, path, visit):
                return False

        return True

    # cycle detection
    def dfs(self, course, adj, path, visit) -> bool:
        if course in path:
            return True

        if course in visit:
            return False

        path.add(course)

        for prerequisite in adj[course]:
            if self.dfs(prerequisite, adj, path, visit):
                return True

        path.remove(course)
        visit.add(course)
        return False

    