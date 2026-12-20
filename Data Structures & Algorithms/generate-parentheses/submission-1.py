class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(i, curr, tot):
            if tot == (2 * n):
                res.append(curr)
                return 
            
            if i < n:
                dfs(i+1, curr + "(", tot + 1)
            
            if tot - i < i:
                dfs(i, curr + ")", tot + 1)

        dfs(0, "", 0)
        return res
    