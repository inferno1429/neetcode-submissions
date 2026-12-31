# Sliding Window — DSA Revision Notes

## 1. What is Sliding Window?

Sliding Window is an algorithmic technique used to solve problems involving **contiguous subarrays or substrings**.

Instead of repeatedly calculating information for every possible subarray, we maintain a window and move it across the array/string.

A window is defined using two pointers:

- `left` — starting position of the window.
- `right` — ending position of the window.

The window represents:

`nums[left : right + 1]`

### Why use Sliding Window?

Consider an array:

`[1, 2, 3, 4, 5]`

Finding the sum of every subarray using brute force involves repeated calculations.

Sliding Window allows us to reuse previously calculated information and avoid unnecessary work.

**Main advantage:** Many O(n²) solutions can be optimized to O(n).

---

# 2. Types of Sliding Window

There are two major types:

1. Fixed Size Sliding Window
2. Variable Size Sliding Window

---

## 3. Fixed Size Sliding Window

### When to identify it?

Look for questions containing:

- Subarray or substring of size `k`.
- Maximum sum of `k` consecutive elements.
- Average of every consecutive window.
- First negative number in every window of size k.
- Maximum or minimum in every window of size k.

**Key observation:** The window size is given and never changes.

### General Template

```python
def fixed_window(nums, k):
    left = 0
    window_sum = 0
    result = float('-inf')

    for right in range(len(nums)):
        window_sum += nums[right]

        if right - left + 1 == k:
            result = max(result, window_sum)

            window_sum -= nums[left]
            left += 1

    return result
```

### How does it work?

1. Expand the window by moving `right`.
2. Add the new element to the window.
3. Check whether the window size equals `k`.
4. Calculate or update the answer.
5. Remove the leftmost element.
6. Move `left` forward.

### Example

Input:

```python
nums = [2, 1, 5, 1, 3, 2]
k = 3
```

| Window | Sum |
|---|---:|
| [2, 1, 5] | 8 |
| [1, 5, 1] | 7 |
| [5, 1, 3] | 9 |
| [1, 3, 2] | 6 |

Output:

```python
9
```

Time Complexity: O(n)

Space Complexity: O(1)

---

## 4. Variable Size Sliding Window

### When to identify it?

Look for questions asking for:

- Longest substring satisfying a condition.
- Smallest subarray satisfying a condition.
- Longest subarray with at most K distinct elements.
- Minimum window containing all required characters.
- Longest substring without repeating characters.

**Key observation:** The window size is not fixed. It expands and shrinks depending on a condition.

### General Template

```python
def variable_window(nums):
    left = 0
    result = 0

    for right in range(len(nums)):

        # Expand window
        # Add nums[right]

        while CONDITION_IS_INVALID:

            # Remove nums[left]
            left += 1

        # Update answer
        result = max(result, right - left + 1)

    return result
```

### How does it work?

1. Move `right` to expand the window.
2. Include the new element.
3. Check whether the window violates the condition.
4. If invalid, shrink the window using `left`.
5. Continue shrinking until the window becomes valid.
6. Update the answer.

### Important formula

Window size:

```python
right - left + 1
```

---

## 5. Important Variable Window Approaches

### A. Longest Valid Window

Goal: Find the maximum length of a window satisfying a condition.

Typical approach:

```python
while condition_is_invalid:
    left += 1

result = max(result, right - left + 1)
```

Remember:

- Expand first.
- Shrink until valid.
- Update maximum length.

Example problems:

- Longest Substring Without Repeating Characters.
- Max Consecutive Ones III.
- Fruit Into Baskets.
- Longest Repeating Character Replacement.

### B. Shortest Valid Window

Goal: Find the minimum length of a window satisfying a condition.

Typical approach:

```python
while condition_is_valid:

    result = min(result, right - left + 1)

    left += 1
```

Remember:

- Expand until the window becomes valid.
- Shrink while it remains valid.
- Update the minimum answer before removing elements.

Example problems:

- Minimum Size Subarray Sum.
- Minimum Window Substring.

---

## 6. Sliding Window with HashMap / Frequency Array

Some problems require tracking element or character frequencies inside the window.

Common data structures:

- Dictionary (`dict`)
- Counter (`collections.Counter`)
- Frequency array (`[0] * 26`)

Example:

```python
freq = {}

freq[s[right]] = freq.get(s[right], 0) + 1
```

When shrinking:

```python
freq[s[left]] -= 1

if freq[s[left]] == 0:
    del freq[s[left]]
```

### When to use frequency tracking?

- Character frequency problems.
- Anagram problems.
- Permutation problems.
- Distinct element problems.
- Problems involving required character counts.

Important problems:

- Permutation in String.
- Find All Anagrams in a String.
- Minimum Window Substring.
- Longest Substring Without Repeating Characters.

---

## 7. Sliding Window Recognition Checklist

Before writing code, ask yourself:

1. Is the question asking about a contiguous subarray or substring?
2. Can I maintain information about a moving range?
3. Is the window size fixed or variable?
4. Do I need a frequency dictionary or just a running sum?
5. What makes the window invalid?
6. When should I shrink the window?
7. When should I update my answer?

If you can answer these questions, you are ready to implement the solution.

---

## 8. Common Mistakes to Avoid

### Mistake 1: Incorrect window size

Wrong:

```python
right - left
```

Correct:

```python
right - left + 1
```

### Mistake 2: Shrinking with `if` instead of `while`

In variable-size problems, one removal might not be enough to restore validity.

Use:

```python
while invalid_condition:
    left += 1
```

### Mistake 3: Updating the answer at the wrong time

For longest valid windows, update after restoring validity.

For shortest valid windows, update while the window is still valid.

### Mistake 4: Forgetting to remove the outgoing element

When moving `left`, update the corresponding window sum or frequency.

### Mistake 5: Assuming every subarray problem uses Sliding Window

Sliding Window is not always appropriate.

For example, when dealing with negative numbers and a target sum, the usual variable-size sum-based approach may fail.

Consider Prefix Sum + HashMap instead.

---

## 9. Complexity Analysis

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Fixed Window | O(n) | O(1) |
| Variable Window | O(n) | O(1) |
| Window + HashMap | O(n) average | O(k) |
| Window + Frequency Array | O(n) | O(1) |

Note: `k` represents the number of distinct elements or the size of the tracked character set, depending on the problem.

Even when a `while` loop is nested inside a `for` loop, the overall complexity can still be O(n).

Why?

Because both pointers move forward at most n times each.

---

## 10. Problems to Revise

### Fixed Size Window

- [ ] Maximum Average Subarray I
- [ ] Maximum Sum Subarray of Size K
- [ ] Find All Anagrams in a String
- [ ] First Negative Integer in Every Window of Size K
- [ ] Sliding Window Maximum

### Variable Size Window — Longest

- [ ] Longest Substring Without Repeating Characters
- [ ] Max Consecutive Ones III
- [ ] Fruit Into Baskets
- [ ] Longest Repeating Character Replacement
- [ ] Longest Subarray of 1's After Deleting One Element

### Variable Size Window — Shortest

- [ ] Minimum Size Subarray Sum
- [ ] Minimum Window Substring
- [ ] Minimum Operations to Reduce X to Zero

### Advanced / Frequency Based

- [ ] Permutation in String
- [ ] Find All Anagrams in a String
- [ ] Substring with Concatenation of All Words
- [ ] Count Number of Nice Subarrays
- [ ] Subarrays with K Different Integers

---

## 11. Final Revision Cheat Sheet

| Problem Type | Approach |
|---|---|
| Exactly K consecutive elements | Fixed Window |
| Maximum sum of K elements | Fixed Window |
| Longest valid substring | Variable Window |
| Shortest valid substring | Variable Window |
| Character frequency | Window + HashMap |
| Anagram / Permutation | Window + Frequency |
| At most K distinct elements | Variable Window + HashMap |
| Negative numbers with target sum | Consider Prefix Sum + HashMap |

### Golden Rules

1. Fixed window → Expand, calculate, remove.
2. Variable window → Expand, shrink until valid, update.
3. Longest window → Update maximum after restoring validity.
4. Shortest window → Update minimum while valid.
5. Always maintain the window's information correctly.
6. Understand why the window moves instead of memorising code.

**Goal:** Recognise the pattern independently, implement it without looking at notes, and explain the time and space complexity.
