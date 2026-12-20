class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for word in strs:
            result.append(f"{len(word)}#{word}")
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result, i, l = [], 0, ""
        while i < len(s):
            j = i
            while s[j] != "#": # 23#pies
                l += s[j]
                j += 1
            result.append(s[j+1 : j+1 + int(l)])
            i = j+1 + int(l)
            l=""
        return result

