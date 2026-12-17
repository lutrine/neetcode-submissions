class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create empty dict to store nums with counts
        d = {}
        # populate dict with counts of each num
        for num in nums:
            d[num] = d.get(num, 0) + 1
        # sort by largest count and store as list
        top = sorted(d, key=lambda num: d[num], reverse=True)
        # slice `k` items from list
        return top[:k]
        