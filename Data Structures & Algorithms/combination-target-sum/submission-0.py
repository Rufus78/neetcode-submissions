class Solution:
    def combinationSum(self, nums: list[int], target: int) -> list[list[int]]:

        result = []
        combination = []

        def backtrack(index, total):

            if total == target:
                result.append(combination.copy())
                return

            if total > target:
                return

            for i in range(index, len(nums)):

                combination.append(nums[i])

                backtrack(i, total + nums[i])

                combination.pop()

        backtrack(0, 0)

        return result   