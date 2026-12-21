class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def dfs(i, cur):
            if i == len(s):
                res.append(cur.copy())
                return

            for j in range(i, len(s)):
                cur_str = s[i : j + 1]
                rev_cur = cur_str[::-1]
                if cur_str != rev_cur:
                    continue
                
                cur.append(cur_str)
                dfs(j+1, cur)
                cur.pop()
            
        dfs(0, [])
        return res