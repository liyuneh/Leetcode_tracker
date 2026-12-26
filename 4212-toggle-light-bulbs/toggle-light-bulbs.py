class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = set()
        for num in bulbs:
            if num not in seen:
                seen.add(num)
            else:
                seen.remove(num)
        # print()
        return sorted(list(seen))