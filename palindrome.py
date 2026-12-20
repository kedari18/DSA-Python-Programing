class Solution:
    def isPalindrome(self, x):
        if str(x) == str(x)[::-1]:
            return True
        return False


if __name__ == "__main__":
    number = 121
    result = Solution().isPalindrome(number)
    print(result)
