import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        def clean_string(s):
            new_s = ""
            valids = string.ascii_lowercase + "0123456789"

            for c in s:
                if c in valids:
                    new_s += c

            return new_s

        new_s = clean_string(s.lower())

        front = 0
        back = len(new_s) - 1

        print(new_s)

        while front <= back:
            print(new_s[front])
            print(new_s[back])
            if new_s[front] != new_s[back]:
                return False
            
            front += 1
            back -= 1

        
        return True
        