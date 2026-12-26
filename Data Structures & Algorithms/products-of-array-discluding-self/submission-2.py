class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        solution = [1] * n

        prefix = 1

        for i in range(n):
            solution[i] = prefix
            prefix *= nums[i] # multiplying by all elements in the nums List

        suffix = 1

        for i in range(n-1, -1, -1): # start: stop: step - start - start at last, stop before -1, decrement by 1
            solution[i] *= suffix
            suffix *= nums[i]

        return solution