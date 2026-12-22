class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # build adj list
        adj = {i:[] for i in range(numCourses)}
        for (course, p) in prerequisites:
            adj[course].append(p)

        # init
        result = []
        visited = set()
        path = set()

        # dfs: detect cycle, and build sorted list
        # return true if has cycle
        def dfs(course) -> bool:
            if course in path:
                return True
            if course in visited:
                return False
            
            path.add(course)
            
            for p in adj[course]:
                if dfs(p):
                    return True
            result.append(course)
            visited.add(course)
            path.remove(course)
            
        # dfs each node
        for course in adj:
            if dfs(course):
                return []

        return result
