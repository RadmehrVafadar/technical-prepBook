# A list describes objects in a line from left to right. Each value gives
# the object's size by its magnitude and its direction by its sign:
# positive moves right, negative moves left. All move at the same speed.
# When two meet, the smaller disappears. If tied, both disappear.
# Return the surviving values in their original order.
#
# [5, 10, -5] -> [5, 10]
# [8, -8] -> []
"""
input: list of int
output: list of int

range of len(nums)? 2-10,000 (inclusive)
range of nums[i]? -1,000/1,000 (excluding zero)
sorted? no
modify? yes
target complexity? no
duplicates? yes
"""

"""
Approach:
Time: O(n)
Space: O(n)
"""

class Solution:
  # 
  def collidingNumbers(self, nums):
    stk = []
    for num in nums:
    """
    # [4, 5, -8] -> [-8]
    stk = [-8]
    num = 
    """
      while stk and stk[-1] > 0 and num < 0:
        # num is larger then stk[-1]
      
        if abs(num) == stk[-1]:
          stk.pop()
          break 
          
        if abs(num) < stk[-1]:
          break
        
        if abs(num) > stk[-1]:
          stk.pop()       
      
      else:
        stk.append(num)
  
    return stk

