class Solution:
    def merge(self, intervals):

        # Sort intervals by starting point
        intervals.sort()

        # Start with the first interval
        result = [intervals[0]]

        # Process remaining intervals
        for start, end in intervals[1:]:

            # Get the last merged interval
            last_end = result[-1][1]

            # If overlapping
            if start <= last_end:
                result[-1][1] = max(last_end, end)

            # If not overlapping
            else:
                result.append([start, end])

        return result