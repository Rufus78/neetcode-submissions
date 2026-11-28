class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:

        candidates.sort()

        result = []
        combination = []

        def backtrack(start, total):

            if total == target:
                result.append(combination.copy())
                return

            if total > target:
                return

            for i in range(start, len(candidates)):

                # Skip duplicate values at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                combination.append(candidates[i])

                # Each element can be used only once
                backtrack(i + 1, total + candidates[i])

                combination.pop()

        backtrack(0, 0)

        return result       