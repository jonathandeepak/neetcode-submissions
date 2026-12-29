class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        string = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        reversed_string = string[::-1]

        return string == reversed_string
