class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        visited = {}

        for index, num in enumerate(nums):

            need = target - num

            if need in visited.keys(): 
                return [visited[need], index]
            else: 
                visited[num] = index