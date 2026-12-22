class Solution:
    def isValid(self, s: str) -> bool:
        valids = {
            "(": ")",
            "{": "}",
            "[": "]"
        }

        stack = []
        i = 0

        while i < len(s):
            c = s[i]

            if c in valids.keys():
                stack.append(c)

            else:
                if not stack:
                    return False

                open_p = stack.pop()
                
                if valids[open_p] != c:
                    return False

            i += 1

        if stack: return False
        return True