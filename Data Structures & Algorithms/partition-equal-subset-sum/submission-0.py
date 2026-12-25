class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        tot = sum(nums)
        if tot % 2 == 1:
            return False
        
        target = tot // 2
        n = len(nums)
        memo = [[None] *  (target + 1) for _ in range(n+1)]

        def dfs(i, curr_sum):
            if curr_sum == target:
                return True
            
            if i >= n:
                return False

            if memo[i][curr_sum] is not None:
                return memo[i][curr_sum]
            
            next_sum = curr_sum + nums[i]
            take = False
            if next_sum <= target:
                take = dfs(i + 1, next_sum)
                
            memo[i][curr_sum] = take or dfs(i+1, curr_sum)
            return memo[i][curr_sum]
        return dfs(0, 0)
            