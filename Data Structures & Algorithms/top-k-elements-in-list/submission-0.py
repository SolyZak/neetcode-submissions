class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        result = [] 
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        for i in range(len(nums) + 1):
            result.append([])
        for num, freq in count.items():
            result[freq].append(num)
        value = []
        for box in reversed(result):
            for nm in reversed(box):
                if k == 0:
                    break
                else:
                    value.append(nm)
                    k -= 1
            if k == 0:
                break
        return(value)
            

