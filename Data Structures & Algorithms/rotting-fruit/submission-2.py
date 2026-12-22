class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        minutes = 0

        rows = len(grid)
        cols = len(grid[0])

        # initial rotten fruits
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))

        # one rottenFruit spread infection in one min, 4 direction
        def infect(rottenFruit:tuple[int, int]) -> bool:
            infectCount = 0
            direction = [[1,0], [-1,0], [0,1], [0,-1]]
            for d in direction:
                pos = (rottenFruit[0]+d[0], rottenFruit[1]+d[1])
                if pos[0] < 0 or pos[0] >= rows or pos[1] < 0 or pos[1] >= cols:
                    continue
                if grid[pos[0]][pos[1]] == 1:
                    grid[pos[0]][pos[1]] = 2
                    queue.append((pos[0], pos[1]))
                    infectCount += 1
            return infectCount > 0

        # util nothing to spread
        while len(queue) > 0:
            levelSize = len(queue)
            infected = False
            # one min pass
            for i in range(levelSize):
                rottenFruit = queue.popleft()
                if infect(rottenFruit):
                    infected = True
            if infected:
                minutes += 1

        # check final status
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1

        return minutes