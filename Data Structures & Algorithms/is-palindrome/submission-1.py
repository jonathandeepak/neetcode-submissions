class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        string = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        reversed_string = string[::-1]

        for i in range(len(string)):
            if string[i] != reversed_string[i]:
                return False
        return True
