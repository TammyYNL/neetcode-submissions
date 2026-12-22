class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # build adj list
        adj = [[] for _ in range(numCourses)]
        for pre, course in prerequisites:
            adj[course].append(pre)

        # init 
        # course -> set of all prerequisites
        memo = {}

        # dfs for each course
        # what's course's direct and indirect prerequisites
        def dfs(course):
            if course in memo:
                return memo[course]

            preList = set()

            for pre in adj[course]:
                preList.add(pre)
                preList.update(dfs(pre))
            
            memo[course] = preList
            return preList

        for i in range(numCourses):
            dfs(i)

        # answer queries
        result = []
        for u,v in queries:
            if u in memo[v]:
                result.append(True)
            else:
                result.append(False)
        return result
