# Assign + or - to each element of nums.
# Return the number of assignments whose sum equals target.
#
# nums = [1, 1, 1, 1, 1], target = 3 -> 5
# nums = [1], target = 1 -> 1


"""
questions?
range of len(nums)? 1-20 (inclusive)
range nums[i]? 0-1,000 (inclusive)
range of target? -1,000/+1,000 (inclusive)
if no assignment equals target? return 0

* - does +0 or -0 change count? yes
* - modify? yes
* - is there a target complexity? no

* - can we disgard of total sum of nums + is larger then the target? yes
* - does parody play into account? yes, if the sum of nums is odd and target is even we cant ever have a solution


2, -2, 1  1        4



sorted? no
limit of +/- ? no

inputs: list of int, int
output: int

"""


"""
time: O(2^n)
space: O(n)
"""



class Solution:
  def targetSums(self, nums, target):
    nums_sum = sum(nums)
    if nums_sum < target or ((nums_sum % 2) != (target % 2)):
      return 0
    
    
    """
    # nums = [1, 1, 1], target = 3 -> 1
    
    recursion(0, 0)
      l = recusion(1, -1) -> 0
      r = 1
      
      1 + 0 = 1
      return 1
    """
    
    def recursion(i, cur_sum):
      if i == len(nums):
        if cur_sum == target:
          return 1
        else:
          return 0
      
      l = recursion(i + 1, cur_sum - nums[i])
      r = recursion(i + 1, cur_sum + nums[i])
    
      return (l + r)
  
    return recursion(0, 0)
