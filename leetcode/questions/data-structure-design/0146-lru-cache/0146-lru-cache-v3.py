# Design a fixed-capacity cache that stores integer keys and values.
# Reading an absent key returns -1. A successful read or write marks
# the key as most recently used. When an insert exceeds capacity,
# evict the least recently used key.
#
# Capacity = 2
# put(1, 10), put(2, 20), get(1) -> 10
# put(3, 30), get(2) -> -1, get(3) -> 30

"""
Questions:
range of values of i? 0-10,000 (inclusive)
range of value of j? 0-100,000 (inclusive)
range of capacity? 1-3,000 (inclusive)


number of calls in total? 200,000 (invlusive)
target complexity? both put and get have to be O(1)


"""

"""
Approach:
time: O(1)
space: O(n)

k = 3
tail -> 10 -> head # 10
cur          after
hashmap = {1:(10), 2:(20), 3:(30)}
"""
class Node:
  def __init__(self, val):
    self.val = val
    self.key = None
    self.next = None
    self.prev = None

class Solution:
  def __init__(self, capacity):
    self.k = capacity
    self.lookup = {}
    
    self.head = Node(-1)
    self.tail = Node(-1)
    self.tail.next = self.head
    self.head.prev = self.tail
  
  def add(self, node):
    cur = self.tail
    after = cur.next
    
    cur.next = node
    node.prev = cur
    
    node.next = after
    
    after.prev = node
  
  def remove(self, node):
    
    prev = node.prev 
    nextNode = node.next
    
    prev.next = nextNode
    nextNode.prev = prev
  
  def put(self, key, value):
    hashmap = self.lookup
    if key in hashmap:
      node = hashmap[key]
      node.val = value
      self.remove(node)
      self.add(node)
      
    else:
      if len(hashmap) == self.k:
        del_node = self.head.prev
        self.remove(del_node)
        del hashmap[del_node.key]
        
      node = Node(value)
      node.key = key
      self.add(node)
      hashmap[key] = node
        
    
  def get(self, key):
    hashmap = self.lookup
    if key in hashmap:
      node = hashmap[key]
      self.remove(node)
      self.add(node)
      return node.val
    else:
      return -1
    
    
    



















