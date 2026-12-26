
class Solution(object):
    def myAtoi(self, s):

        i = 0
        n = len(s)

        while i < n and s[i] == ' ':
            i += 1

        sign = 1

        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1

        num = 0

        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord('0')
            num = num * 10 + digit

            if sign * num < -2**31:
                return -2**31
            if sign * num > 2**31 - 1:
                return 2**31 - 1

            i += 1

        return sign * num


# Testing
obj = Solution()

print(obj.myAtoi("42"))
print(obj.myAtoi(" -042"))
print(obj.myAtoi("1337c0d3"))
print(obj.myAtoi("0-1"))
print(obj.myAtoi("words and 987"))
