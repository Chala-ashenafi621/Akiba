class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        total = 0
        n = len(piles)
        for i in range(n // 3, n, 2):
            total += piles[i]
        return total
