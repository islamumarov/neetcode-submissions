class Solution:
    def numDecodings(self, s: str) -> int:
        def inner(s):
            if len(s) == 0:
                return 1
            if s[0] == "0":
                return 0

            if len(s) == 1:
                return inner(s[1:])
            if s[:2] > "26":
                return inner(s[1:])
            
            return inner(s[1:]) + inner(s[2:])
        

        return inner(s)

