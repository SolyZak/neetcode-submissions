class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        valuesDict = {}
        for i, j in enumerate(nums):
            if (target - j) in valuesDict:
                return[valuesDict[target - j],i]
                break
            else:
                valuesDict[j] = i
        
        
