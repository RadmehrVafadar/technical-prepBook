# Given coin denominations and a target amount, return how many different
# combinations make exactly that amount. You can reuse each denomination.
#
# amount = 5, coins = [1, 2, 5] -> 4
# amount = 3, coins = [2] -> 0

"""
questions:
input: int, coins is list of int
output: int

is coins ordered? no
range of amount? 0-5,000 (inclusive)
range of len(coins)? 1-300 (inclusive)
range of coins[i]? 1-5000 (inclusive)
duplicates in coins? no
the order of the count does not matter? yes
is there a target complexity? no
re-use the same number? yes

if ammount is zero, return 1
if we cant sum using demoninations we return 0
"""

"""
approach:
time: O( n choose m)
space: O(n*m)
"""

"""
time: O(n*m)
space: O(m)

ammount = 3
coins = [1, 2]


"""


class Solution:
  def coinChangeII(amount, coins):
    cache_dp = [0 for _ in range(amount+1)]
    
    # | 2 2 1 1 | 2
    # | 1 1 1 1 | 1
    # | -------
    # | 3 2 1 0
    
    """
    amount = 3
    coins = [1, 2] # 2
    coin = 2
    cache_dp = [1,1,1,1]
    dp = [0,2,1,1]
    index = 2
    right = 4
    right_sum = 1
    
    """
    
    
    for coin in coins:
      dp = [0 for _ in range(amount+1)]
      
      for index in range(amount, -1, -1):
        if index == amount:
          dp[index] = 1
          continue
        
        right = index + coin
        if right <= amount:
          right_sum = dp[right]
        else:
          right_sum = 0
        
        dp[index] = right_sum + cache_dp[index]
      
      cache_dp = dp
    
    return cache_dp[0]
        
        
          
        
        
          
          
          
          
        



