class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        if len(str1) < len(str2):
            gcd = len(str2) % len(str1)
            return str1[:len(str1)-gcd]
        else:
            gcd = len(str1) % len(str2)
            return str2[:len(str2)-gcd]
