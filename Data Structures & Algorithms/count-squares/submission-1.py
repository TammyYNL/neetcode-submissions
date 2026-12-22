class CountSquares:

    def __init__(self):
        self.allPoints = {}

    def add(self, point: List[int]) -> None:
        x, y = point
        self.allPoints[(x,y)] = self.allPoints.get((x,y), 0) + 1

    def count(self, point: List[int]) -> int:
        result = 0
        for p1, o1 in self.allPoints.items():
            if p1[0] == point[0]:
                size = p1[1] - point[1]
                if size == 0:
                    continue

                p2Up = point[0]-size, point[1]
                p3Up = p1[0]-size, p1[1]
                numUpSquares = o1 * self.allPoints.get(p2Up, 0) * self.allPoints.get(p3Up,0)
                result += numUpSquares

                p2Down = point[0]+size, point[1]
                p3Down = p1[0]+size, p1[1]
                numDownSquares = o1 * self.allPoints.get(p2Down, 0) * self.allPoints.get(p3Down,0)
                result += numDownSquares
                
        return result
