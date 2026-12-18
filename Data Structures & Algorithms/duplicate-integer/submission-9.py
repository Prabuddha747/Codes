class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
            return len(set(nums)) < len(nums)



            #reason why list(set(nums)) can't be compared to nums because both the arrays are now of different length and only same length array's element can be compared 