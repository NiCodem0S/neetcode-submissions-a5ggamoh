class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        f = 0
        b = len(numbers) - 1 # 0 0 1 2 3 3 5 8 9

        while f < b:
            if numbers[f] + numbers[b] == target:
                return [1+f,1+b]
            if numbers[f] + numbers[b] > target:
                b-=1
            if numbers[f] + numbers[b] < target:
                f+=1