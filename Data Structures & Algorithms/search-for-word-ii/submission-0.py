class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:

        # Build Trie
        root = {}

        for word in words:
            node = root

            for char in word:
                if char not in node:
                    node[char] = {}

                node = node[char]

            node["#"] = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, node):

            char = board[r][c]

            if char not in node:
                return

            node = node[char]

            # Word found
            if "#" in node:
                result.append(node["#"])
                del node["#"]

            # Mark cell as visited
            board[r][c] = "*"

            # Explore 4 directions
            directions = [
                (1, 0),   # down
                (-1, 0),  # up
                (0, 1),   # right
                (0, -1)   # left
            ]

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != "*":
                        dfs(nr, nc, node)

            # Backtrack
            board[r][c] = char

        # Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result