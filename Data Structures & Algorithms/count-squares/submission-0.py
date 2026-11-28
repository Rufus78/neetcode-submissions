from collections import defaultdict

class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point):
        x, y = point
        self.points[(x, y)] += 1

    def count(self, point):
        x, y = point
        result = 0

        for (x1, y1), frequency in self.points.items():

            # Candidate must be diagonally opposite
            if x1 == x or y1 == y:
                continue

            # Equal horizontal and vertical distances
            if abs(x1 - x) != abs(y1 - y):
                continue

            corner1 = (x, y1)
            corner2 = (x1, y)

            result += (
                frequency
                * self.points.get(corner1, 0)
                * self.points.get(corner2, 0)
            )

        return result