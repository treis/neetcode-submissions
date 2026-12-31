class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        l = 0
        r = len(numbers)-1

        # Two pointer works for an O(1) extra space for a sorted array - know to use two pointer?

        while l < r: # while the left pointer is less than the right pointers...
            cur_sum = numbers[l] + numbers[r] # track current sum

            if cur_sum > target: # if the sum is greater than the target, we need to go left 
                r -= 1 
            elif cur_sum < target: # if the sum is lesser than the target, we need to go right
                l += 1
            else: 
                return [l + 1, r + 1] # If we don't need to do anything as a result of the condition chain, we've found the right answer

        return [] #  Until we find a solution, or we don't find one

