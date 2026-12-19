class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def dfs(i, curr, tot):
            if tot == target:
                res.append(curr.copy())
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                
                new_tot = tot + candidates[j]
                if new_tot > target:
                    break

                curr.append(candidates[j])
                dfs(j+1, curr, new_tot)
                curr.pop()
                
        
        dfs(0, [], 0)

        return res