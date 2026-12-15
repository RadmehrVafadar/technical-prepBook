# Given sorted, non-overlapping intervals and one new interval, return the
# sorted intervals after inserting the new interval and merging any overlaps.
#
# Input: [[1, 3], [6, 9]], [2, 5]
# Output: [[1, 5], [6, 9]]

"""
questions:
input: list of list of ints, list of int
output: list of list of ints

range of len(intervals)? 0-10,000
always get 1 new interval
is intervals sorted? yes
modify intervals? yes
range of interval[i]? 0-100,000 (inclusive)
can interval start and end at same point? yes it would be the same eg. [3, 3]
will input be wellformed? yes


target complextiy? no
what is overlapping? if the start is equal to another end
duplicate? yes
"""

"""
time: O(n)
space: O(n)
"""
