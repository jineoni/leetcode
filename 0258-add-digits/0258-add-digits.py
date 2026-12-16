class Solution:
    def addDigits(self, num: int) -> int:
        while True:
            digitsum = 0
            if num < 10:
                return num
            while num >= 10:
                digitsum += (num%10)
                num //= 10
            digitsum += num
            num = digitsum