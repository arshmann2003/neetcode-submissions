class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        wordMap = defaultdict(list)

        for word in strs:
            sortedWord = "".join(sorted(word))
            wordMap[sortedWord].append(word)
            
        
        return list(wordMap.values())