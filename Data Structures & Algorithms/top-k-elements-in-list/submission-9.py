from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {} #key: number, value: frequency
        freqSortedArr = [[] for i in range(len(nums)+1)]
        maxFrequency = 1

        for n in nums:
            freqMap[n] = 1 + freqMap.get(n, 0)
            if freqMap[n] > maxFrequency:
                maxFrequency = freqMap[n]
        
        for n,f in freqMap.items():
            freqSortedArr[f].append(n)
        
        resultArr = []

        while k > 0 and maxFrequency > 0:
            for n in freqSortedArr[maxFrequency]:
                resultArr.append(n)
                k -= 1
                if k == 0:
                    return resultArr
            maxFrequency -= 1

        return resultArr
