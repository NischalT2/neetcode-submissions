class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        def dfs(i, curr):
            for j in range(i, len(nums)):
                curr.append(nums[j])
                res.append(curr.copy())
                
                dfs(j+1, curr)
                curr.pop()
        
        dfs(0, [])
        
        return res
