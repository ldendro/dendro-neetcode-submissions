class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        total = n
        while total != 1:
            num = str(total)
            total = 0
            for i in range(len(num)):
                total += int(num[i]) ** 2
            if total in seen:
                return False
            seen.add(total)

        return True