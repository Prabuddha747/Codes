class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #set - takes only unique nums 
        # list - takes all the numbers

        # given - list 
        # list cov to set (unique num ka ek collection)
            # print(nums)
            set1 = set(nums)
            # print(set1)
            set2 = list(set1)
           
            # print(set2)
            return len(nums) > len(set2)
            

        