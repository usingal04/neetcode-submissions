class Solution:
    def checkPali(self, s, left, right):
        res = 0
        while left >= 0 and right < len(s) and s[right] == s[left]:
            left -= 1
            right += 1
            res += 1
        return res

    def countSubstrings(self, s: str) -> int:
        res = 0

        for i in range(len(s)):
            res += self.checkPali(s, i, i)
            res += self.checkPali(s, i, i+1)
        return res
