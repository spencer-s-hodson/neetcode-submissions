class Solution:
    def isValid(self, s: str) -> bool:
        valids = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        
        stack = []

        for c in s:
            if c in valids:
                stack.append(c)

            else:
                if stack and valids[stack[-1]] == c:
                    stack.pop()

                else:
                    return False

                

        return False if stack else True
            