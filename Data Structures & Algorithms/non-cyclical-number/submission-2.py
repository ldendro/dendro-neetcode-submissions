class Solution:
    def isHappy(self, n: int) -> bool:
        def sumOfSquares(num):
            total = 0

            while num:
                digit = num % 10
                digit = digit ** 2
                total += digit
                num = num // 10

            return total
            
        slow, fast = n, sumOfSquares(n)
        while slow != fast:
            fast = sumOfSquares(fast)
            fast = sumOfSquares(fast)
            slow = sumOfSquares(slow)
        return True if slow == 1 else False
