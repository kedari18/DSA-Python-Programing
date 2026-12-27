class Solution:
    def convert(self, s, numRows):

        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows

        currentRow = 0
        direction = 1

        for char in s:

            rows[currentRow] += char

            if currentRow == 0:
                direction = 1

            elif currentRow == numRows - 1:
                direction = -1

            currentRow += direction

        return "".join(rows)


# Main program
obj = Solution()

s = "PAYPALISHIRING"

print("Example 1:", obj.convert(s, 3))
print("Example 2:", obj.convert(s, 4))
print("Example 3:", obj.convert("A", 1))