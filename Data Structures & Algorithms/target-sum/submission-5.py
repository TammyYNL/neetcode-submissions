class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = [{} for _ in range(len(nums)+1)]

        # init
        # sum -> num of ways
        dic = {}
        dic[0] = 1
        memo[len(nums)] = dic

        for i in range(len(nums)-1, -1, -1):
            dic = {}
            next_dic = memo[i+1]
            for next_sum in next_dic:
                ways = next_dic[next_sum]

                new_sum_add = next_sum + nums[i]
                if new_sum_add in dic:
                    dic[new_sum_add] = dic[new_sum_add] + ways
                else:
                    dic[new_sum_add] = ways

                new_sum_minus = next_sum - nums[i]
                if new_sum_minus in dic:
                    dic[new_sum_minus] = dic[new_sum_minus] + ways
                else:
                    dic[new_sum_minus] = ways
            memo[i] = dic
        
        result = 0
        final_dic = memo[0]
        for total_sum in final_dic:
            if total_sum == target:
                result += final_dic[total_sum]
        return result