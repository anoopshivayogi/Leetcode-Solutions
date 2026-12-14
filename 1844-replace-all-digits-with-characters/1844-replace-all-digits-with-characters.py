class Solution:
    def replaceDigits(self, s: str) -> str:
        # Solution 1 - using brute force
        # Time = O(n) 
        # Space = O(n) - converting from immutable strings to mutable lists

        s = list(s)

        for i in range(0, len(s) - 1, 2):
            skip_digit = int(s[i+1])
            replace = chr((ord(s[i]) + skip_digit) % (26 + ord('a')))
            s[i+1] = replace

        return "".join(s)
