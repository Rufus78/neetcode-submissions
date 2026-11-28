class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        result = []
        subset = []

        def backtrack(index):

            # Every current subset is valid
            result.append(subset.copy())

            for i in range(index, len(nums)):

                # Include current number
                subset.append(nums[i])

                # Explore further choices
                backtrack(i + 1)

                # Remove current number
                subset.pop()

        backtrack(0)

        return result