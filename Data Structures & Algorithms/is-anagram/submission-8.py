class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        fs = {}
        ss = {}
        for i in s:
            if i not in fs:
                fs[i] = 1
            else:
                fs[i] += 1
        for j in t:
            if j not in ss:
                ss[j] = 1
            else:
                ss[j] += 1
        if fs == ss:
            return True
        else:
            return False

        