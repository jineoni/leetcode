class Solution:
    def dfs(self, image, x, y, original, color):
        m = len(image)
        n = len(image[0])

        if x >= m or y >= n or x < 0 or y < 0 or image[x][y] != original:
            return

        image[x][y] = color

        self.dfs(image, x-1, y, original, color)
        self.dfs(image, x+1, y, original, color)
        self.dfs(image, x, y-1, original, color)
        self.dfs(image, x, y+1, original, color)

    def floodFill(self, image, sr, sc, color):
        original = image[sr][sc]

        if original == color:
            return image

        self.dfs(image, sr, sc, original, color)

        return image