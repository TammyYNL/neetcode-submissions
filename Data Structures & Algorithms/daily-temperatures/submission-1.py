class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        days = len(temperatures)
        results = [0] * days
        # index of increasing numbers
        stack=[]
        
        for i in range(days-1, -1, -1):
            while stack and temperatures[stack[-1]] <= temperatures[i]:
                stack.pop()

            if stack:
                results[i] = stack[-1] - i

            stack.append(i)
            
        return results