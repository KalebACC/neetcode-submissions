class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        left = 0
        right = window - 1  # indexing

        # build s1 permutation family
        s1_fam = dict()
        for char in s1:
            if char in s1_fam:
                s1_fam[char] += 1
            else:
                s1_fam[char] = 1

        while right < len(s2):
            s2_fam = dict()

            for i in range(left, right + 1):
                char = s2[i]

                if char in s2_fam:
                    s2_fam[char] += 1
                else:
                    s2_fam[char] = 1

            if s1_fam == s2_fam:
                return True

            left += 1
            right += 1
            
        return False