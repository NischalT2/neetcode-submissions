class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.isWord = True

    def search(self, word: str) -> bool:
        return self.dfs(word, self.root, 0)
    
    def dfs(self, word, curr, i):
        if len(word) == i:
            return curr.isWord
        
        c = word[i]

        if c == ".":
            for child in curr.children.values():
                if self.dfs(word, child, i + 1):
                    return True

            return False
        
        if c not in curr.children:
            return False
        
        return self.dfs(word, curr.children[c], i + 1)