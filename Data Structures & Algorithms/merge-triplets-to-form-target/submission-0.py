class Solution:
    def mergeTriplets(self, triplets, target):

        found_x = False
        found_y = False
        found_z = False

        for a, b, c in triplets:

            # Ignore triplets that exceed the target
            if a > target[0] or b > target[1] or c > target[2]:
                continue

            # Check which target values this triplet provides
            if a == target[0]:
                found_x = True

            if b == target[1]:
                found_y = True

            if c == target[2]:
                found_z = True

        return found_x and found_y and found_z