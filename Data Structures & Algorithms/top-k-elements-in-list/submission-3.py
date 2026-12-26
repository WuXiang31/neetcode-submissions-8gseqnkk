class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        frequency = [[] for _ in range(len(nums) + 1)]
        result = []

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for n, f in count.items():
            frequency[f].append(n)

        for f in range(len(frequency)-1, 0, -1):
            for num in frequency[f]:
                result.append(num)

            if len(result) == k:
                return result
