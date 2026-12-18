class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = {}

        for num in nums: 
            counts[num] = 1 + counts.get(num , 0)
        
        array = []

        for num, cnt in counts.items():
            array.append([cnt, num])
        array.sort()

        solution = []
        while len(solution) < k:
            solution.append(array.pop()[1])
        
        return solution