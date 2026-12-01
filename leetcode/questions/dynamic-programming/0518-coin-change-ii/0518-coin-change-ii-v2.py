# Given coin denominations and a target amount, return how many distinct
# combinations add up to the target. Each denomination can be used any number
# of times. Return 0 if the target cannot be formed.
#
# Input: amount = 5, coins = [1, 2, 5]
# Output: 4
#
# Input: amount = 3, coins = [2]
# Output: 0
"""
Questions:
input: amount -> int, coins -> list of int
output: int

range of amount? 0-5,000 (inclusive)
range of coins len(list)? 1-300 (inclusive)
range of coins[i]? 1-5,000 (inclusive)
coins sorted? no
modify? yes
target complexity? no
if amount = 0 return 1
"""

"""
Approach:
Time: O(n * m) 
Space: O(m)
"""

class Solution:
  def coinChangeTwo(self, amount, coins):
    dp = [0] * (amount+1)
    dp[0] = 1
    
    for i in range(len(coins)-1, -1, -1):
      nextDP = [0] * (amount+1)
      nextDP[0] = 1
      
      for a in range(1, amount+1):
        nextDP[a] = dp[a]
        if (a - coins[i]) >= 0:
          nextDP[a] += nextDP[a - coins[i]]
        
      dp = nextDP
    
    return dp[amount]
    
    
  