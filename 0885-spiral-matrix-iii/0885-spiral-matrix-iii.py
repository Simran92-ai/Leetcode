class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> list[list[int]]:

        result = [[rStart, cStart]]

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        steps = 1
        d = 0

        while len(result) < rows * cols:

            for _ in range(2):
                dr, dc = directions[d]

                for _ in range(steps):
                    rStart += dr
                    cStart += dc

                    if 0 <= rStart < rows and 0 <= cStart < cols:
                        result.append([rStart, cStart])

                d = (d + 1) % 4

            steps += 1

        return result
