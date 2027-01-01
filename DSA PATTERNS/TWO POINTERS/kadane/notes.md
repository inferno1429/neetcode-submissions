Santhosh, let's properly understand **Kadane's Algorithm**. This is one of the most important array patterns in DSA. It appears in maximum subarray problems and has variations involving circular arrays, products and dynamic programming.

I want you to understand the logic, not memorise the implementation.

# 1. What is Kadane's Algorithm?

Kadane's Algorithm is used to find the **maximum sum of a contiguous subarray** in an array.

Contiguous means the elements must be next to each other.

### Example

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
```

Our task is to find the contiguous subarray with the maximum sum.

Consider:

```python
[4, -1, 2, 1]
```

Sum = 4 - 1 + 2 + 1 = **6**

Therefore, our answer is 6.

# 2. Understand the intuition

Imagine you're walking through an array and calculating the sum.

You have two variables:

- `sumi`: Current subarray sum.
- `maxi`: Maximum sum encountered so far.

Let's take a simple example:

```python
nums = [2, -3, 4, -1, 2]
```

Initially:

```python
sumi = 0
maxi = nums[0]
```

Now iterate through the array.

| num | sumi | maxi |
|---|---:|---:|
| 2 | 2 | 2 |
| -3 | -1 | 2 |
| 4 | 3 | 3 |
| -1 | 2 | 3 |
| 2 | 4 | 4 |

Our answer is 4.

But wait!

Why did we get 4 after adding the last element?

Because the best subarray is:

```python
[4, -1, 2]
```

Its sum is 5, actually.

Let's correct the table:

| num | sumi | maxi |
|---|---:|---:|
| 2 | 2 | 2 |
| -3 | -1 | 2 |
| 4 | 3 | 3 |
| -1 | 2 | 3 |
| 2 | 4 | 4 |

The table shows that our original approach is incorrect because we carried a negative sum from the previous subarray.

We need to reset the running sum when it becomes negative.

# 3. The actual Kadane's Algorithm

The key logic:

**If the current sum becomes negative, discard it and start a new subarray.**

```python
class Solution:
    def maxSubArray(self, nums):
        sumi = 0
        maxi = nums[0]

        for num in nums:
            sumi += num

            maxi = max(maxi, sumi)

            if sumi < 0:
                sumi = 0

        return maxi
```

Now let's dry-run it:

`nums = [2, -3, 4, -1, 2]`

| num | sumi before reset | maxi | Action |
|---|---:|---:|---|
| 2 | 2 | 2 | Continue |
| -3 | -1 | 2 | Reset |
| 4 | 4 | 4 | Continue |
| -1 | 3 | 4 | Continue |
| 2 | 5 | 5 | Continue |

Answer = **5**

Subarray = `[4, -1, 2]`

### Complexity

- Time: O(n)
- Space: O(1)

### Important edge case

```python
nums = [-5, -2, -8, -1]
```

Answer = -1.

This is why we initialize:

```python
maxi = nums[0]
```

Instead of `maxi = 0`.

Otherwise, an all-negative array would incorrectly return zero.

---

# 4. Kadane's Algorithm: Your problem-solving roadmap

I have divided the questions into three levels.

## Easy — Build your foundation

| # | Problem | Platform |
|---|---|---|
| 1 | Maximum Subarray | [LeetCode 53](https://leetcode.com/problems/maximum-subarray/?utm_source=chatgpt.com) |
| 2 | Maximum Subarray Sum | [GFG](https://www.geeksforgeeks.org/problems/kadanes-algorithm-1587115620/1?utm_source=chatgpt.com) |
| 3 | Maximum Sum of an Hourglass | [LeetCode 2428](https://leetcode.com/problems/maximum-sum-of-an-hourglass/?utm_source=chatgpt.com) |
| 4 | Maximum Ascending Subarray Sum | [LeetCode 1800](https://leetcode.com/problems/maximum-ascending-subarray-sum/?utm_source=chatgpt.com) |

**Goal:** Understand how to maintain a running sum and maximum sum.

## Medium — Strengthen your understanding

| # | Problem | Platform |
|---|---|---|
| 1 | Maximum Product Subarray | [LeetCode 152](https://leetcode.com/problems/maximum-product-subarray/?utm_source=chatgpt.com) |
| 2 | Maximum Sum Circular Subarray | [LeetCode 918](https://leetcode.com/problems/maximum-sum-circular-subarray/?utm_source=chatgpt.com) |
| 3 | Maximum Absolute Sum of Any Subarray | [LeetCode 1749](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/?utm_source=chatgpt.com) |
| 4 | Maximum Subarray Sum with One Deletion | [LeetCode 1186](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/?utm_source=chatgpt.com) |
| 5 | Maximum Sum of Two Non-Overlapping Subarrays | [LeetCode 1031](https://leetcode.com/problems/maximum-sum-of-two-non-overlapping-subarrays/?utm_source=chatgpt.com) |

**Goal:** Learn how Kadane's idea changes when additional conditions are introduced.

## Hard — Advanced applications

| # | Problem | Platform |
|---|---|---|
| 1 | Maximum Sum of 3 Non-Overlapping Subarrays | [LeetCode 689](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/?utm_source=chatgpt.com) |
| 2 | Maximum Sum Rectangle in a 2D Matrix | [GFG](https://www.geeksforgeeks.org/problems/maximum-sum-rectangle/1?utm_source=chatgpt.com) |
| 3 | K-Concatenation Maximum Sum | [LeetCode 1191](https://leetcode.com/problems/k-concatenation-maximum-sum/?utm_source=chatgpt.com) |
| 4 | Maximum Subarray Sum with Length at Least K | [GFG](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-at-least-k-elements/1?utm_source=chatgpt.com) |

**Goal:** Combine Kadane's Algorithm with prefix sums, dynamic programming and other techniques.

---

# 5. How I want you to approach this pattern

Don't rush through all these questions.

Follow this sequence:

1. Understand basic Kadane's Algorithm.
2. Solve Maximum Subarray without looking at the solution.
3. Solve Maximum Ascending Subarray Sum.
4. Move to Maximum Product Subarray.
5. Learn Circular Maximum Subarray.
6. Move towards advanced variations.

**My advice:** Spend more time understanding why an algorithm works than how quickly you can implement it.

---

# 6. Test your understanding

Before moving to the next problem, solve this manually.

```python
nums = [3, -4, 5, -1, 6, -7, 2]
```

Tell me:

1. What is the maximum subarray sum?
2. Which subarray produces that sum?
3. At which element does Kadane's Algorithm reset `sumi`?

I'll check your reasoning before we move to Maximum Product Subarray.
