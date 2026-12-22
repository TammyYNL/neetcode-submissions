class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build adj list
        adj = {i: [] for i in range(numCourses)}
        for (course, prerequisite) in prerequisites:
            adj[course].append(prerequisite)

        visit = set()
        # dfs for each course
        for course in adj:
            hasCycle = self.dfs(course, adj, set(), visit)
            if hasCycle:
                return False

        return True

    # cycle detection
    def dfs(self, course, adj, path, visit) -> bool:
        if course in path:
            return True

        if course in visit:
            return False

        path.add(course)
        visit.add(course)

        for prerequisite in adj[course]:
            hasCycle = self.dfs(prerequisite, adj, path, visit)
            if hasCycle:
                return True

        path.remove(course)
        return False

    