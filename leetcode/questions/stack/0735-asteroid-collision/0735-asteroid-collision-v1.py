# Integers represent asteroids in a row. Magnitude is size, and positive
# and negative values move right and left, respectively, at equal speed.
# When two meet, the smaller one disappears. Equal sizes destroy both.
# Return the survivors in their original order after all collisions.

# [5, 10, -5] -> [5, 10]
# [8, -8] -> []
"""
Questions:
int: nums, list of ints
output: list of ints

range of len(nums)? 2-10,000 (inclusive)
range of nums[i]? -1,000-1,000 not including zero
duplicate? yes
modify? yes 
order? any
target complexity? no
"""

"""
Apporach:
Time: O(n)
Space: O(n)
[5, 10, -5]

stk = [-5]
if stk[-1] < newVal
"""

class Solution:
    def collision(self, nums):
        stk = []
  # [5, 10, -5] -> [5, 10]
  # stk = [5, 10]
  # astroids = 
  #
  
  # [5, 6, 4, -6] -> [5]
  # stk = [5]
        for asteroid in nums:
            while stk and stk[-1] > 0 and asteroid < 0:
                if abs(asteroid) > stk[-1]:
                    stk.pop()
                else:
                    if abs(asteroid) == stk[-1]:
                        stk.pop()
                    break
            else:
                stk.append(asteroid)

        return stk
        