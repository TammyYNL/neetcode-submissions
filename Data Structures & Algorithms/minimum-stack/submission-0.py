class MinStack:

    def __init__(self):
        self.stack = [(0, float('inf'))]

    def push(self, val: int) -> None:
        curVal, curMin = self.stack[-1]
        self.stack.append((val, min(curMin, val)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
