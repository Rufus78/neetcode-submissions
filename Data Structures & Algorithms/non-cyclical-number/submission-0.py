class Solution:
    def isHappy(self, n):
        seen = set()

        while n != 1:

            # If the number repeats, we found a cycle
            if n in seen:
                return False

            # Remember this number
            seen.add(n)

            # Calculate sum of squared digits
            total = 0

            for digit in str(n):
                total += int(digit) ** 2

            # Update n
            n = total

        return True