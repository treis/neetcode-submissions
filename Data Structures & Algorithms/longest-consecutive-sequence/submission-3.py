class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0

        nums = set(nums)

        lookup = {}
        
        for num in nums:
            if num - 1 not in nums:
                lookup[f'{num}'] = 0

        longest = 0

        for num in lookup:
            current = int(num)
            while current in nums: 
                lookup[num] += 1
                current += 1

                if lookup[num] > longest:
                    longest = lookup[num]

        return longest