class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 0: return 0
        mySet = set()
        maxSequence = 1

        for n in nums:
            if n not in mySet:
                mySet.add(n)
        
        for n in nums:
            if (n-1) not in mySet:
                iterator = 1
                while (n + iterator) in mySet:
                    if(iterator+1) > maxSequence:
                        maxSequence = iterator + 1
                    iterator += 1
        return maxSequence
