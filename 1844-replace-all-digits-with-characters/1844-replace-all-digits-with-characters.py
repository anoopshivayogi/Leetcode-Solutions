class Solution:
    def replaceDigits(self, s: str) -> str:

        s = list(s)

        for i in range(0, len(s) - 1, 2):
            skip_digit = int(s[i+1])
            replace = chr(ord(s[i]) + skip_digit)
            s[i+1] = replace

        return "".join(s)
