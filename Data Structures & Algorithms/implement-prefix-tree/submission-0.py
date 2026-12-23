class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        node = self.root

        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()

            node = node.children[c]

        node.is_end_of_word = True


    def search(self, word: str) -> bool:
        node = self.root

        for c in word:
            if c not in node.children:
                return False

            node = node.children[c]

        if node.is_end_of_word:
            return True
        
        return False
        

    def startsWith(self, prefix: str) -> bool:
        node = self.root

        for c in prefix:
            if c not in node.children:
                return False

            node = node.children[c]

        return True
        
        