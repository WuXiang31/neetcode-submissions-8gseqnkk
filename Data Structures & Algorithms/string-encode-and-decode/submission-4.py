class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs: 
            word_lens = str(len(s))
            parts.append(word_lens + "#" + s)
        encode = "".join(parts)
        return encode


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j +=1
            length = int(s[i: j])
            start = j+1
            end = j+1+ length
            res.append(s[start: end])
            i = end
        return res