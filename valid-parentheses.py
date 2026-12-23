
class Solution:
    def isValid(self, s):

        stack = []

        for i in s:

            if i == '(' or i == '{' or i == '[':
                stack.append(i)

            else:
                if len(stack) == 0:
                    return False

                top = stack.pop()

                if (i == ')' and top != '(') or \
                   (i == '}' and top != '{') or \
                   (i == ']' and top != '['):
                    return False

        return len(stack) == 0


# Run the solution
s = input("Enter parentheses: ")

obj = Solution()
result = obj.isValid(s)

print("Valid Parentheses:", result)
    