class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        buckets = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            map[n] = map.get(n, 0) + 1

        for n, count in map.items():
            buckets[count].append(n)

        topK = []
        for i in range(len(buckets) - 1, -1, -1):
            for val in buckets[i]:
                topK.append(val)

                if len(topK) == k:
                    return topK
