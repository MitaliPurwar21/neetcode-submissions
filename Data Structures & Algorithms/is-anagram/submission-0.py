class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        countS, countT = {}, {}

        # building the hashmap
        for i in range(len(s)):
            # second param is just default val 0 that is if key s[i]
            # doesnt exist then thatget func will return default val 0
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)

        # iterate to make sure if the counts are the same
        # what if the key doesnt exist in countT, so we use get so it returns
        # default 0 and doesnt throw error
        # not this- if countS[c] != countT[c]: but
        # if countS[c] != countT.get([c]):
            
        for c in countS: 
            if countS[c] != countT.get(c, 0):
                return False
        
        return True
        
        


        