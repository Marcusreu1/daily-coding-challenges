# 2470. Number of Subarrays With LCM Equal to K
# Difficulty: Medium
# https://leetcode.com/problems/number-of-subarrays-with-lcm-equal-to-k/

"""
PROBLEM:
Given an integer array nums and an integer k, return the number of subarrays
of nums where the least common multiple (LCM) of the subarray's elements is
equal to k.

A subarray is a contiguous non-empty sequence of elements within an array.
The least common multiple of an array is the smallest positive integer that
is divisible by all the elements of the array.

EXAMPLES:
Input: nums = [3, 6, 2, 7, 1], k = 6 -> Output: 4
Valid subarrays: [3,6], [3,6,2], [6], [6,2]

Input: nums = [3], k = 2 -> Output: 0

CONSTRAINTS:
- 1 <= nums.length <= 1000
- 1 <= nums[i], k <= 1000

LCM & PRUNING RULES:
lcm(a, b) = (a * b) // gcd(a, b)
LCM is monotonically non-decreasing as elements are added to a subarray.

Pruning conditions when expanding right pointer j from start i:
1. If curr_lcm > k: future LCMs will also be > k -> break.
2. If k % curr_lcm != 0: k is not a multiple of curr_lcm, and future LCMs
   will be multiples of curr_lcm -> can never reach k -> break.

VISUALIZATION (nums = [3, 6, 2], k = 6):
i = 0 (start at 3):
├── j = 0: lcm(1, 3) = 3  -> 3 != 6, 6 % 3 == 0 (continue)
├── j = 1: lcm(3, 6) = 6  -> 6 == 6 -> count += 1 (count = 1)
└── j = 2: lcm(6, 2) = 6  -> 6 == 6 -> count += 1 (count = 2)

i = 1 (start at 6):
├── j = 1: lcm(1, 6) = 6  -> 6 == 6 -> count += 1 (count = 3)
└── j = 2: lcm(6, 2) = 6  -> 6 == 6 -> count += 1 (count = 4)

i = 2 (start at 2):
└── j = 2: lcm(1, 2) = 2  -> 2 != 6, 6 % 2 == 0 -> loop ends

Total = 4 ✓
"""

# STEP 1: Initialize answer counter and array length
# STEP 2: Fix subarray starting index i and maintain running LCM
# STEP 3: Expand ending index j and update running LCM
# STEP 4: Prune early if curr_lcm > k or k is not divisible by curr_lcm
# STEP 5: Increment answer whenever curr_lcm equals k

import math
from typing import List


class Solution:
    def subarrayLCM(self, nums: List[int], k: int) -> int:
        n = len(nums)                              # Length of input array
        ans = 0                                    # Count of valid subarrays

        for i in range(n):                         # Subarray start index
            curr_lcm = 1                           # Multiplicative identity for LCM
            for j in range(i, n):                  # Subarray end index
                curr_lcm = math.lcm(curr_lcm, nums[j])

                if curr_lcm > k or k % curr_lcm != 0:
                    break                          # Prune impossible future subarrays

                if curr_lcm == k:
                    ans += 1                       # Valid subarray found

        return ans                                 # Total subarrays with LCM == k

"""
WHY EACH PART:
- curr_lcm = 1: Starting at 1 guarantees math.lcm(1, nums[i]) == nums[i].
- math.lcm(curr_lcm, nums[j]): Computes cumulative LCM across subarray nums[i..j].
- if curr_lcm > k or k % curr_lcm != 0: Since LCM never shrinks when appending
  more elements, exceeding k or failing to divide k means no extension from j
  can ever equal k.
- if curr_lcm == k: Records each contiguous subarray whose LCM is exactly k.

HOW IT WORKS (Example: nums = [3, 6], k = 6):

i = 0, curr_lcm = 1:
├── j = 0: curr_lcm = lcm(1, 3) = 3 -> 3 <= 6, 6 % 3 == 0, 3 != 6 -> ans = 0
└── j = 1: curr_lcm = lcm(3, 6) = 6 -> 6 <= 6, 6 % 6 == 0, 6 == 6 -> ans = 1

i = 1, curr_lcm = 1:
└── j = 1: curr_lcm = lcm(1, 6) = 6 -> 6 <= 6, 6 % 6 == 0, 6 == 6 -> ans = 2

Return ans = 2 ✓

KEY TECHNIQUE:
- Two-pointer / nested expansion over contiguous subarrays
- Incremental LCM computation
- Early pruning using monotonicity and divisibility properties

EDGE CASES:
- Single element equal to k (nums = [6], k = 6): Returns 1 ✓
- Single element not equal to k (nums = [3], k = 2): Returns 0 ✓
- Elements greater than k (nums = [7, 6], k = 6): i=0 breaks at j=0 (7 > 6); i=1 finds [6] -> Returns 1 ✓
- k not divisible by an element (nums = [4, 6], k = 6): i=0 breaks at j=0 since lcm(1,4)=4 and 6 % 4 != 0 ✓

TIME COMPLEXITY: O(n^2) in the worst case (e.g., all elements equal to k),
                   with early pruning reducing work in many cases.
SPACE COMPLEXITY: O(1) - Only constant extra variables are used.

CONCEPTS USED:
- Least Common Multiple (LCM) & Greatest Common Divisor (GCD)
- Contiguous subarrays
- Early pruning / optimization
"""
