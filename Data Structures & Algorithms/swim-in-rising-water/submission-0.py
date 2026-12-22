class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # max elevation, cell
        minHeap = []
        visited = set()
        direction = [[0,1],[0,-1],[1,0],[-1,0]]
        n = len(grid)
        
        cur = (0,0)
        target = (n-1,n-1)
        curElevation = grid[0][0]
        heapq.heappush(minHeap, (curElevation, cur))
        while cur != target:
            curElevation, cur = heapq.heappop(minHeap)
            if cur in visited:
                continue
            visited.add(cur)
            for dx, dy in direction:
                nxt = (cur[0]+dx, cur[1]+dy)
                if nxt[0] >= 0 and nxt[0] < n and nxt[1] >= 0 and nxt[1] < n:
                    nxtElevation = grid[nxt[0]][nxt[1]]
                    pathElevation = max(nxtElevation, curElevation)
                    heapq.heappush(minHeap, (pathElevation, nxt))
                
        return curElevation


            