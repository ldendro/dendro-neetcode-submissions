class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        idx = len(digits)-1
        while carry == 1 and idx >= 0:
            if digits[idx] == 9:
                digits[idx] = 0
                idx -= 1
            else:
                digits[idx] += 1
                carry = 0

        if carry == 1:
            digits.append(0)
            digits[0] = 1

        return digits
