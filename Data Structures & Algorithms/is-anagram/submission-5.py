class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        myMap = {}
        for c in range(len(s)):
            if(s[c] in myMap):
                myMap[s[c]] += 1
            else:
                myMap[s[c]] = 1
        for c2 in range(len(t)):
            if (t[c2] in myMap):
                myMap[t[c2]] -= 1
            else:
                return False
        
        for val in myMap.values():
            if(val != 0):
                return False
        return True

            