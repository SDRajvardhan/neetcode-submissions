class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        newDict = {}
        for num in nums:
            newDict[num] = newDict.get(num, 0) + 1
        sorted_count = sorted(newDict, key=newDict.get, reverse=True)
        return sorted_count[:k]
