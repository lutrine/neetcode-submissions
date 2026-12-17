class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lists = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in lists:
                lists[key] = []
            lists[key].append(word)
        return list(lists.values())