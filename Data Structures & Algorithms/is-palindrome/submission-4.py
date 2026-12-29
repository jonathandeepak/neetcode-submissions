class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        string = ""
        for c in s:
            if c.isalnum():
                string += c.lower()
        return string == string[::-1]
