class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in "H" + hamsters + "H" :
            return -1

        
        far = -1
        total = 0

        for i in range(len(hamsters)):
            if hamsters[i] == "H":
                if i + 1 < len(hamsters) and hamsters[i + 1] == "H":
                    if far < i:
                        total += 1

                elif far < i:
                    far = i + 2
                    total += 1
        
        return total