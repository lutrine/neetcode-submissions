class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) # add len to res
            res += "#"         # add `#` to res
            res += s           # add str to res
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        # loop through string
        while i < len(s):
            j = i                               # make second pointer
            while s[j] != "#":                  # make `j` stop at `#`
                j += 1
            length = int(s[i:j])                # digits between i and j are the length
            string = s[j + 1 : j + length + 1]  # get str from start to end of word
            res.append(string)                  # append str to res
            i = j + length + 1                  # move i to start of next length
        return res
