class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numFreq = defaultdict(int)
        for num in nums:
            numFreq[num] += 1

        freqNumbersSorted = list(numFreq.items())
        freqNumbersSorted = sorted(list(numFreq.items()), key=lambda x: x[1], reverse=True)

        i = 0
        res = []
        while k > 0 and i < len(freqNumbersSorted):
            res.append(freqNumbersSorted[i][0])
            k -= 1
            i += 1
        return res

