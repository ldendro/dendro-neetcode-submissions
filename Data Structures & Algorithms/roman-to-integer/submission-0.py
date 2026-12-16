class Solution:
    def romanToInt(self, s: str) -> int:
        numerals = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        subtractors = {
            'I': {'V', 'X'},
            'X': {'L', 'C'},
            'C': {'D', 'M'}
        }

        res = 0
        for i in range(len(s)-1, -1, -1):
            if i < len(s)-1:
                if s[i] in subtractors and s[i+1] in subtractors[s[i]]:
                    res -= numerals[s[i]]
                else:
                    res += numerals[s[i]]
            else:
                res += numerals[s[i]]   

        return res