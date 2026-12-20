# Give each element of nums a + or - sign, keeping the original order.
# Return how many sign assignments produce a sum equal to target.
#
# nums = [1, 1, 1, 1, 1], target = 3 -> 5
# nums = [1], target = 1 -> 1

"""
questions:
range len(nums)? 1-20 (inclusive)
range of nums[i]? 0-1,000 (inclusive)
does +0/-0 count? yes each zero doubles the number of ways
modify list? on
range of target? -1,000/+1,000 (inclusive)
if nums is empty? no
target complexity? no

inputs: list of ints, int
output: int
"""

"""
time: O(2^n)
space: O(n)
"""

class Solution:
  def targetSum(self, nums, target):
    sum_nums = sum(nums)
    
    if sum_nums < target or (sum_nums % 2 != target % 2):
      return 0
    """
    [1, 1, 1]. target=1 -> 3
    
    
    """
    def backtracking(i, cur_sum):
      if i == len(nums):
        if cur_sum == target:
          return 1
        else:
          return 0
      
      l = backtracking(i + 1, cur_sum - nums[i])
      r = backtracking(i + 1, cur_sum + nums[i])
  
      return (l + r)
  
    return backtracking(0, 0)













