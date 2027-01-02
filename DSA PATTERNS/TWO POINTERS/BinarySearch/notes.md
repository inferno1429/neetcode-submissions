# Binary Search — Pattern Revision Notes

> Category: Searching Algorithms  
> Difficulty: Easy → Hard  
> Core Concept: Divide and Conquer  
> Time Complexity: O(log N)  
> Space Complexity: O(1) for iterative binary search

---

# 1. What is Binary Search?

Binary Search is an efficient searching algorithm that repeatedly divides a search space into two halves.

Instead of checking every element, we eliminate half of the remaining search space at each iteration.

### Example

Array:

`[2, 4, 6, 8, 10, 12, 14]`

Target = 10

Initially:

- left = 0
- right = 6
- mid = (0 + 6) // 2 = 3
- nums[mid] = 8

Since 8 < 10, eliminate the left half.

Now:

- left = 4
- right = 6
- mid = 5
- nums[mid] = 12

Since 12 > 10, eliminate the right half.

Now:

- left = 4
- right = 4
- mid = 4
- nums[mid] = 10

Target found!

### Why O(log N)?

At every iteration, the search space becomes half.

N → N/2 → N/4 → N/8 → ... → 1

Therefore:

`log₂(N)` iterations.

---

# 2. Pattern 1 — Classic Binary Search

### When to recognise this pattern?

- Searching for a particular target.
- Array is sorted.
- Need to return the index of the target.
- Target may or may not exist.

### Template

```python
def binarySearch(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1
```

### Important points

1. Use `left <= right` because both boundaries are inclusive.
2. If middle element is smaller, search right.
3. If middle element is larger, search left.
4. If the search space becomes empty, return -1.

### Problems

- Binary Search
- Search Insert Position
- Guess Number Higher or Lower

---

# 3. Pattern 2 — Lower Bound

### What is Lower Bound?

Lower Bound finds the first index where:

`nums[index] >= target`

In simple words, find the first element greater than or equal to the target.

### Example

```python
nums = [1, 2, 2, 2, 4, 5]
target = 2
```

Output:

`1`

Because index 1 is the first position containing an element >= 2.

Another example:

```python
nums = [1, 3, 5, 7]
target = 4
```

Output:

`2`

Because nums[2] = 5, which is the first element >= 4.

### Template

```python
def lowerBound(nums, target):
    left = 0
    right = len(nums)

    while left < right:
        mid = left + (right - left) // 2

        if nums[mid] >= target:
            right = mid
        else:
            left = mid + 1

    return left
```

### Remember

- Lower Bound = First element >= target.
- It can return `len(nums)` if no valid element exists.
- Duplicates are handled automatically.

---

# 4. Pattern 3 — Upper Bound

### What is Upper Bound?

Upper Bound finds the first index where:

`nums[index] > target`

In simple words, find the first element strictly greater than the target.

### Example

```python
nums = [1, 2, 2, 2, 4, 5]
target = 2
```

Output:

`4`

Because nums[4] = 4 is the first element greater than 2.

### Template

```python
def upperBound(nums, target):
    left = 0
    right = len(nums)

    while left < right:
        mid = left + (right - left) // 2

        if nums[mid] > target:
            right = mid
        else:
            left = mid + 1

    return left
```

### Important relationship

```text
Lower Bound = First element >= target

Upper Bound = First element > target
```

### Finding frequency using binary search

For a sorted array:

`frequency = upperBound - lowerBound`

Example:

```python
nums = [1, 2, 2, 2, 4, 5]
target = 2
```

Lower Bound = 1

Upper Bound = 4

Frequency = 4 - 1 = 3

---

# 5. Pattern 4 — First and Last Occurrence

### When to recognise?

- Sorted array.
- Duplicates are present.
- Need the first or last occurrence of a target.
- Need to count occurrences.

### First occurrence

Find the first position where:

`nums[mid] == target`

When found, don't stop. Continue searching left.

```python
def firstOccurrence(nums, target):
    left = 0
    right = len(nums) - 1
    ans = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            ans = mid
            right = mid - 1

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return ans
```

### Last occurrence

When found, continue searching right.

```python
def lastOccurrence(nums, target):
    left = 0
    right = len(nums) - 1
    ans = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            ans = mid
            left = mid + 1

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return ans
```

### Frequency

```python
first = firstOccurrence(nums, target)
last = lastOccurrence(nums, target)

if first == -1:
    return 0

return last - first + 1
```

---

# 6. Pattern 5 — Binary Search on Answer

This is one of the most important binary search patterns.

### What is Binary Search on Answer?

Sometimes the problem doesn't ask us to search for an element inside an array.

Instead, it asks us to find the minimum or maximum possible answer satisfying certain conditions.

We binary search over the answer space.

### How to recognise?

Look for questions containing:

- Minimum possible maximum.
- Maximum possible minimum.
- Smallest capacity.
- Minimum time required.
- Minimum speed.
- Allocate books.
- Split array into subarrays.
- Ship packages within D days.

### Core idea

Suppose we need to find the minimum capacity required to ship packages within D days.

Instead of trying every capacity, binary search over possible capacities.

Example:

```python
weights = [1, 5, 4, 4, 2, 3]
days = 3
```

Possible capacity:

- Minimum = max(weights) = 5
- Maximum = sum(weights) = 19

Therefore:

```python
left = 5
right = 19
```

Now binary search between 5 and 19.

For every middle capacity, check:

Can we ship all packages within 3 days?

If YES:
- Capacity is sufficient.
- Try a smaller capacity.

If NO:
- Capacity is insufficient.
- Increase capacity.

### Generic template

```python
def binarySearchAnswer(left, right):

    while left < right:
        mid = left + (right - left) // 2

        if isPossible(mid):
            right = mid

        else:
            left = mid + 1

    return left
```

This template assumes we are searching for the minimum feasible answer.

### Important concept: Monotonicity

Binary Search on Answer works when the feasibility condition is monotonic.

Example:

```text
Capacity:  5  6  7  8  9  10  11  12

Possible:  N  N  N  Y  Y   Y   Y   Y
```

Once an answer becomes possible, all larger answers remain possible.

We can eliminate half the search space.

### Common problems

- Koko Eating Bananas
- Capacity To Ship Packages Within D Days
- Split Array Largest Sum
- Allocate Books
- Minimum Days to Make M Bouquets
- Aggressive Cows

---

# 7. Pattern 6 — Search in Rotated Sorted Array

### When to recognise?

- Array was originally sorted.
- Array has been rotated.
- Need to find a target in O(log N).

Example:

```python
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
```

### Core observation

Even after rotation, at least one half of the array is always sorted.

We identify which half is sorted and determine whether the target belongs there.

### Template

```python
def search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[left] <= nums[mid]:

            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        # Right half is sorted
        else:

            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
```

### Remember

At every iteration:

1. Find middle.
2. Check whether left half is sorted.
3. If sorted, check whether target lies inside it.
4. Otherwise, search the other half.
5. If left half isn't sorted, right half must be sorted.

---

# 8. Pattern 7 — Find Minimum in Rotated Sorted Array

Example:

```python
nums = [4, 5, 6, 7, 0, 1, 2]
```

Answer = 0

### Core observation

Compare middle element with the rightmost element.

- If `nums[mid] > nums[right]`, minimum lies on the right.
- Otherwise, minimum lies at mid or on the left.

### Template

```python
def findMin(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] > nums[right]:
            left = mid + 1

        else:
            right = mid

    return nums[left]
```

---

# 9. Pattern 8 — Peak Element

### What is a Peak Element?

An element that is greater than its neighbours.

Example:

```python
nums = [1, 2, 3, 1]
```

Peak = 3

### Core observation

Compare the middle element with the next element.

- If `nums[mid] < nums[mid + 1]`, a peak exists on the right.
- Otherwise, a peak exists at mid or on the left.

### Template

```python
def findPeakElement(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < nums[mid + 1]:
            left = mid + 1

        else:
            right = mid

    return left
```

---

# 10. How to Identify the Correct Pattern

| Problem statement clue | Pattern |
|---|---|
| Find an element in sorted array | Classic Binary Search |
| First element >= target | Lower Bound |
| First element > target | Upper Bound |
| First/last occurrence | Boundary Binary Search |
| Count occurrences | Lower + Upper Bound |
| Minimum possible maximum | Binary Search on Answer |
| Maximum possible minimum | Binary Search on Answer |
| Rotated sorted array | Modified Binary Search |
| Find minimum in rotated array | Rotated Binary Search |
| Find a peak element | Binary Search on Slope |

---

# 11. Common Mistakes to Avoid

### Mistake 1: Incorrect loop condition

For inclusive boundaries:

```python
while left <= right:
```

For half-open boundaries:

```python
while left < right:
```

Understand which template you are using. Don't randomly change conditions.

### Mistake 2: Infinite loops

Incorrect:

```python
left = mid
```

If left already equals mid, the search might never progress.

For a standard inclusive search:

```python
left = mid + 1
right = mid - 1
```

For a lower-bound search:

```python
right = mid
```

### Mistake 3: Incorrect mid calculation

Preferred:

```python
mid = left + (right - left) // 2
```

This avoids potential integer overflow in languages like Java and C++.

Python integers don't have this overflow issue.

### Mistake 4: Forgetting duplicates

When searching for the first or last occurrence, finding the target doesn't mean the search is finished.

Continue searching in the required direction.

### Mistake 5: Ignoring the monotonic property

Binary Search on Answer requires a monotonic feasibility condition.

If the possible/impossible condition doesn't form a consistent boundary, ordinary binary search cannot be applied directly.

### Mistake 6: Wrong search space

For Binary Search on Answer, carefully identify:

- Minimum possible answer.
- Maximum possible answer.
- Feasibility condition.

Incorrect boundaries can cause wrong answers even when the binary search logic is correct.

---

# 12. Complexity Cheat Sheet

| Operation | Time Complexity |
|---|---|
| Classic Binary Search | O(log N) |
| Lower Bound | O(log N) |
| Upper Bound | O(log N) |
| First/Last Occurrence | O(log N) |
| Rotated Sorted Search | O(log N) |
| Find Minimum Rotated Array | O(log N) |
| Find Peak Element | O(log N) |
| Binary Search on Answer | O(log R × C) |

Where:

- N = number of elements.
- R = size of the answer search space.
- C = complexity of the feasibility function.

For example, if checking a capacity requires traversing the entire array, C = O(N).

Total complexity = O(N log R).

---

# 13. Revision Checklist

Before solving a binary search problem, ask yourself:

1. Is the array sorted?
2. Is there a monotonic property?
3. Am I searching for an element or an answer?
4. Do I need the first occurrence or last occurrence?
5. What are my search boundaries?
6. What condition allows me to eliminate half?
7. Am I searching for the minimum feasible or maximum feasible answer?
8. Can my loop get stuck?

---

# 14. Recommended Practice Order

### Level 1 — Foundation

1. Binary Search
2. Search Insert Position
3. First and Last Position of Element in Sorted Array
4. Find First and Last Position of Element
5. Count Occurrences in Sorted Array

### Level 2 — Modified Binary Search

6. Search in Rotated Sorted Array
7. Find Minimum in Rotated Sorted Array
8. Find Peak Element
9. Single Element in a Sorted Array
10. Search a 2D Matrix

### Level 3 — Binary Search on Answer

11. Koko Eating Bananas
12. Capacity to Ship Packages Within D Days
13. Minimum Days to Make M Bouquets
14. Aggressive Cows
15. Allocate Books
16. Split Array Largest Sum
17. Magnetic Force Between Two Balls

### Level 4 — Advanced

18. Median of Two Sorted Arrays
19. Find K-th Smallest Pair Distance
20. Find K-th Smallest Number in Multiplication Table

---

# Final Takeaway

Binary Search isn't just about searching in a sorted array.

There are three major ways to think about it:

1. **Search for a value:** Find an element in an ordered search space.
2. **Search for a boundary:** Find the first or last position satisfying a condition.
3. **Search for an answer:** Find the smallest or largest feasible answer using a monotonic condition.

Master these three ideas, and most binary search problems become variations of patterns you already understand.
