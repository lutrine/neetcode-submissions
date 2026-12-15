class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # create dict for each string
        s_dict = {}
        # loop through each string
        for i in range(len(s)):
            s_dict[s[i]] = s_dict.get(s[i], 0) + 1
        for i in range(len(s)):
            if s_dict.get(t[i], 0) == 0:
                return False
            s_dict[t[i]] = s_dict.get(t[i], 0) - 1
        return True
