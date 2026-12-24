class Solution:
    def removeElement(self, nums, val):

        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k = k + 1

        return k


# Input
nums = [3, 2, 2, 3]
val = 3

# Create object
obj = Solution()

# Call function
k = obj.removeElement(nums, val)

# Print output
print("Number of elements:", k)
print("Updated array:", nums[:k])