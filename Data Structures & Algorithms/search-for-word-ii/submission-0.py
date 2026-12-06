class TrieNode():
    def __init__(self):
        self.children = {}
        self.isWord = False

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.isWord = True
        
        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(i, j, curr, word):
            if (i < 0 or j < 0 or i == ROWS or j == COLS or board[i][j] not in curr.children or (i, j) in visit):
                return 
            
            visit.add((i, j))
            curr = curr.children[board[i][j]]
            word += board[i][j]
            if curr.isWord:
                res.add(word)
            
            dfs(i-1, j, curr, word)
            dfs(i+1, j, curr, word)
            dfs(i, j-1, curr, word)
            dfs(i, j+1, curr, word)
            visit.remove((i, j))
        
        for i in range(ROWS):
            for j in range(COLS):
                dfs(i, j, root, "")
        
        return list(res)