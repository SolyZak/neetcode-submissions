from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        StrsDict = defaultdict(list)
        for i in strs: 
            li = [0] * 26
            for j in i:
                li[ord(j) - ord('a')] += 1
            StrsDict[tuple(li)].append(i)
        return(list(StrsDict.values()))

            
               

         
            
           
            