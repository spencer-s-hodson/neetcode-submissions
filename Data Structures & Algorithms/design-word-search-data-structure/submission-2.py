import string

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()

            node = node.children[c]

        node.is_end_of_word = True
        

    def search(self, word: str, node=None) -> bool:
        if not node: node = self.root

        for i in range(len(word)):
            if word[i] == ".":
                for c in node.children.keys():
                    result = self.search(c + word[i + 1:], node)
                    if result:
                        return True

                return False

            if word[i] not in node.children:
                return False

            node = node.children[word[i]]

        if node.is_end_of_word:
            return True

        return False
        
