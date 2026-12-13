class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}
        def inner(s):
            if len(s) == 0:
                return 1
            if s[0] == "0":
                return 0

            if len(s) == 1:
                return 1
            if s in cache:
                return cache[s]

            if s[:2] > "26":
                return inner(s[1:])
            
            cache[s] = inner(s[1:]) + inner(s[2:])
            return cache[s]

        return inner(s)

