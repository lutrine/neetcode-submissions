class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create empty dict to store nums with counts
        d = {}

        # populate dict with counts of each num
        for num in nums:
            d[num] = d.get(num, 0) + 1

        # bucket i holds every num that appears exactly i times
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, count in d.items():
            buckets[count].append(num)
        
        # walk buckets from highest count to lowest, collecting nums until we have k
        res = []
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        