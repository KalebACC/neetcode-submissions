class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        family1 = dict()
        family2 = dict()


        for char in s:
            if char in family1:
                family1[char] +=1
            else:
                family1[char] =1
        
        for char in t:
            if char in family2:
                family2[char] +=1
            else:
                family2[char] =1
        
        return family2 == family1
        
        

