class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        num_rows = len(heights)
        num_cols = len(heights[0])
        # down, up, right, left
        direction = [[1,0],[-1,0],[0,1],[0,-1]]
        result = []

        def bfs(queue, island) -> None:
            while queue:
                cell_r, cell_c = queue.popleft()
                for d in direction:
                    new_r = cell_r + d[0]
                    new_c = cell_c + d[1]
                    # out of bounds
                    if new_c < 0 or new_c >= num_cols or new_r < 0 or new_r >= num_rows:
                        continue
                    # visited
                    if island[new_r][new_c]:
                        continue
                    # can flow
                    if heights[new_r][new_c] >= heights[cell_r][cell_c]:
                        island[new_r][new_c] = 1
                        queue.append((new_r, new_c))
        
        # can flow from Atlantic to Pacific
        atlantic_island = [[0]*num_cols for r in range(num_rows)]
        atlantic_queue = deque()
        for c in range(num_cols):
            atlantic_island[num_rows-1][c] = 1
            atlantic_queue.append((num_rows-1,c))
        for r in range(num_rows-1):
            atlantic_island[r][num_cols-1] = 1
            atlantic_queue.append((r,num_cols-1))

        bfs(atlantic_queue, atlantic_island)

        # can flow from Pacific to Atlantic as well
        pacific_island = [[0]*num_cols for r in range(num_rows)]
        pacific_queue = deque()
        for c in range(num_cols):
            pacific_island[0][c] = 1
            pacific_queue.append((0,c))
        for r in range(1, num_rows):
            pacific_island[r][0] = 1
            pacific_queue.append((r,0))

        bfs(pacific_queue, pacific_island)

        for r in range(num_rows):
            for c in range(num_cols):
                if atlantic_island[r][c] == 1 and pacific_island[r][c] == 1:
                    result.append([r,c])
        
        return result

