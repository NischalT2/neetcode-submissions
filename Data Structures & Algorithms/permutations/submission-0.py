class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        def dfs(curr, ind_curr):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            
            for j in range(len(nums)):
                if j in ind_curr:
                    continue
                    
                curr.append(nums[(j)])
                ind_curr.add(j)
                
                dfs(curr, ind_curr)
                curr.pop()
                ind_curr.remove(j)
        
        cur_ind = set()
        dfs([], cur_ind)

        return res