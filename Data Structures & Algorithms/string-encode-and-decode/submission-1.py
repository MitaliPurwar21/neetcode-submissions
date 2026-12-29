class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            parts.append(str(len(s))+"#"+s)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":   #find end of no
                j += 1
            length = int(s[i:j]) # no before hash
            start = j+1 #word starts after hash
            end = start + length
            result.append(s[start:end])
            i = end
        return result
