class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        freq = {}

        for i in range(len(chars)):
            freq[chars[i]] = limits[i]

        score = 0

        for ch in word:
            if ch in freq and freq[ch] > 0:
                score += 1
                freq[ch] -= 1

        return score