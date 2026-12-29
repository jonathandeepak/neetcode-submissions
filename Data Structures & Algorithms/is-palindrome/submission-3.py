class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        string = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        return string == string[::-1]
