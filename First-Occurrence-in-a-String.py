class Solution:
    def strStr(self, haystack, needle):

        for i in range(len(haystack) - len(needle) + 1):

            if haystack[i:i + len(needle)] == needle:
                return i

        return -1


# Main program
obj = Solution()

haystack = "sadbutsad"
needle = "sad"

result = obj.strStr(haystack, needle)

print("Output:", result)