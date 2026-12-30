class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(path, remain):
            if len(remain) == 0:
                result.append(path.copy())
                return

            for num in remain.copy():
                path.append(num)
                remain.remove(num)

                dfs(path, remain)

                path.pop()
                remain.add(num)

        dfs([], set(nums))
        return result
