class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]

        def dfs(i, curr):
            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    continue

                curr.append(nums[j])
                res.append(curr.copy())
                dfs(j+1, curr)
                curr.pop()
            
        dfs(0, [])
        return res