class Solution:
    def eraseOverlapIntervals(self, intervals):

        # Sort by ending time
        intervals.sort(key=lambda x: x[1])

        remove_count = 0
        prev_end = intervals[0][1]

        # Process remaining intervals
        for start, end in intervals[1:]:

            # Overlap
            if start < prev_end:
                remove_count += 1

            # No overlap
            else:
                prev_end = end

        return remove_count