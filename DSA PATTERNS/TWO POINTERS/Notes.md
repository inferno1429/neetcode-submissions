# TWO POINTERS — DSA REVISION HANDBOOK

## 1. What is Two Pointers?

Two Pointers is an algorithmic technique where we use two variables (pointers) to traverse a data structure, usually an array or string.

Instead of using nested loops, we strategically move two pointers to reduce unnecessary operations.

### Why do we use it?

Consider finding two numbers whose sum equals a target.

**Brute Force:**
```python
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            return [i, j]
```

Time Complexity: O(n²)

**Two Pointers:**
```python
left = 0
right = len(nums) - 1

while left < right:
    total = nums[left] + nums[right]

    if total == target:
        return [left, right]
    elif total < target:
        left += 1
    else:
        right -= 1
```

Time Complexity: O(n)

We reduced the time complexity from O(n²) to O(n).

---

# 2. TYPES OF TWO POINTERS PATTERNS

There are 7 important patterns to understand.

1. Opposite Direction / Converging Pointers
2. Same Direction / Slow and Fast Pointers
3. Read and Write Pointers
4. Two Pointers on Two Different Arrays
5. Fast and Slow Pointers in Linked Lists
6. Inward Pointers for Palindrome / String Problems
7. Partitioning Using Two Pointers

---

# PATTERN 1: OPPOSITE DIRECTION / CONVERGING POINTERS

### Concept

One pointer starts at the beginning, and another starts at the end.

Both pointers move towards each other.

```text
[1, 2, 3, 4, 5, 6, 7]

 L                 R

Move L →          ← Move R

        L       R

             L/R
```

### When should you identify this pattern?

Look for:
- A sorted array.
- Finding two numbers satisfying a condition.
- Finding pairs.
- Maximizing or minimizing a value using two endpoints.
- Problems involving comparing elements from opposite ends.

### General Template

```python
left = 0
right = len(nums) - 1

while left < right:

    # Calculate something
    total = nums[left] + nums[right]

    if total == target:
        return [left, right]

    elif total < target:
        left += 1

    else:
        right -= 1
```

### How do you decide which pointer to move?

For a sorted array:

- If the current sum is too small → increase left.
- If the current sum is too large → decrease right.
- If the condition is satisfied → process the answer.

**Important:** This movement logic depends on the problem. Don't blindly apply it to every converging-pointer problem.

### Practice Questions

**Easy**
1. [167. Two Sum II – Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

**Medium**

2. [15. 3Sum](https://leetcode.com/problems/3sum/)

### Key Takeaway

Whenever you see a sorted array and need to find pairs or optimize a condition involving two elements, think about converging pointers.

---

# PATTERN 2: SAME DIRECTION / SLOW AND FAST POINTERS

### Concept

Both pointers start from the beginning and move in the same direction.

Usually:
- Slow pointer represents a position or boundary.
- Fast pointer explores the array.

```text
[1, 2, 3, 4, 5, 6]

 S  F

 S     F

 S        F
```

The fast pointer explores elements while the slow pointer tracks a useful position.

### When should you identify this pattern?

Look for:
- Maintaining a valid sequence.
- Removing elements.
- Skipping unwanted elements.
- Detecting duplicates.
- Processing an array without using extra space.

### General Template

```python
slow = 0

for fast in range(len(nums)):

    if condition:
        nums[slow] = nums[fast]
        slow += 1

return slow
```

Here, fast explores every element.

Slow moves only when we find an element that should be retained.

### Example: Move Zeroes

Input:
```python
nums = [0, 1, 0, 3, 12]
```

We want all zeroes at the end.

The slow pointer tracks where the next non-zero element should go.

### Practice Questions

**Easy**
1. [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)

**Easy**
2. [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

### Key Takeaway

When one pointer explores and another tracks the position where useful elements should go, think about same-direction pointers.

---

# PATTERN 3: READ AND WRITE POINTERS

### Concept

This is a specialized form of same-direction pointers.

One pointer reads elements, and another writes elements into their correct positions.

- Read pointer: Finds useful elements.
- Write pointer: Places useful elements.

```text
[1, 2, 2, 3, 4, 4, 5]

 W  R

Read the element.

If it is useful:
    nums[W] = nums[R]
    W += 1
```

### When should you identify this pattern?

Look for:
- In-place modification.
- Removing unwanted elements.
- Removing duplicates.
- Filtering an array.
- Maintaining relative order.
- O(1) extra space requirements.

### General Template

```python
write = 0

for read in range(len(nums)):

    if condition(nums[read]):

        nums[write] = nums[read]
        write += 1

return write
```

The condition determines which elements should be retained.

### Important Difference: Pattern 2 vs Pattern 3

They are closely related.

Pattern 2 describes the pointer movement strategy.

Pattern 3 describes the read-and-write responsibility of the pointers.

You will frequently use both ideas together.

### Practice Questions

**Easy**
1. [27. Remove Element](https://leetcode.com/problems/remove-element/)

**Medium**
2. [80. Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/)

### Key Takeaway

If a problem asks you to modify an array in-place without creating another array, consider read/write pointers.

---

# PATTERN 4: TWO POINTERS ON TWO DIFFERENT ARRAYS

### Concept

Each pointer belongs to a different array.

We compare their current elements and move one or both pointers depending on the condition.

```text
nums1 = [1, 3, 5]
         i

nums2 = [2, 4, 6]
         j
```

Both arrays are traversed independently.

### When should you identify this pattern?

Look for:
- Merging two sorted arrays.
- Comparing two strings.
- Finding common elements.
- Checking whether one sequence matches another.
- Processing two sorted sequences.

### General Template

```python
i = 0
j = 0

while i < len(nums1) and j < len(nums2):

    if nums1[i] < nums2[j]:
        i += 1

    elif nums1[i] > nums2[j]:
        j += 1

    else:
        # Process matching elements
        i += 1
        j += 1
```

The pointer movement depends on the problem.

### Practice Questions

**Easy**
1. [88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)

**Easy**
2. [349. Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/)

### Key Takeaway

When you are given two arrays or strings and need to compare or combine them, think about two independent pointers.

---

# PATTERN 5: FAST AND SLOW POINTERS IN LINKED LISTS

### Concept

Two pointers traverse a linked list at different speeds.

- Slow pointer moves one step.
- Fast pointer moves two steps.

```python
slow = head
fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

### Why does this work?

The fast pointer moves twice as quickly as the slow pointer.

This creates useful properties:

1. Finding the middle of a linked list.
2. Detecting a cycle.
3. Finding where two pointers meet inside a cycle.

### When should you identify this pattern?

Look for:
- Finding the middle node.
- Detecting cycles.
- Finding the starting point of a cycle.
- Problems involving linked-list traversal without knowing its length.

### General Template

```python
slow = head
fast = head

while fast and fast.next:

    slow = slow.next
    fast = fast.next.next

return slow
```

### Practice Questions

**Easy**
1. [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)

**Easy**
2. [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)

### Key Takeaway

Whenever a linked-list problem involves finding the middle or detecting a cycle, think about fast and slow pointers.

---

# PATTERN 6: INWARD POINTERS — PALINDROME AND STRING PROBLEMS

### Concept

Start from both ends of a string and compare characters.

Move towards the middle while checking whether the required condition is satisfied.

```text
s = "racecar"

 L           R

Compare s[L] and s[R].

 L         R

   L     R

     L/R
```

### When should you identify this pattern?

Look for:
- Palindrome checking.
- Reversing a string.
- Comparing characters from opposite ends.
- Ignoring unwanted characters.
- Checking whether a string can become a palindrome after modifications.

### General Template

```python
left = 0
right = len(s) - 1

while left < right:

    if s[left] != s[right]:
        return False

    left += 1
    right -= 1

return True
```

### Important Variation

Sometimes you need to skip unwanted characters.

```python
while left < right:

    if not s[left].isalnum():
        left += 1
        continue

    if not s[right].isalnum():
        right -= 1
        continue

    if s[left].lower() != s[right].lower():
        return False

    left += 1
    right -= 1

return True
```

Notice the use of `continue`.

It prevents comparing characters before both pointers reach valid positions.

### Practice Questions

**Easy**
1. [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)

**Easy**
2. [345. Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string/)

### Key Takeaway

If you need to compare or process characters from both ends, think about inward pointers.

---

# PATTERN 7: PARTITIONING USING TWO POINTERS

### Concept

Partitioning means arranging elements based on a particular condition.

For example:
- Move all even numbers to one side.
- Move all odd numbers to another side.
- Separate positive and negative numbers.
- Arrange elements based on a condition.

One pointer identifies elements that belong on one side, while another identifies elements that belong on the other side.

### Example

Input:
```python
nums = [3, 1, 2, 4]
```

Expected:
```python
[2, 4, 3, 1]
```

All even numbers should appear before odd numbers.

### General Template

```python
left = 0
right = len(nums) - 1

while left < right:

    if condition_left(nums[left]):
        left += 1

    elif condition_right(nums[right]):
        right -= 1

    else:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1
```

### When should you identify this pattern?

Look for:
- Grouping elements.
- Separating elements based on conditions.
- Rearranging arrays in-place.
- Placing elements into different partitions.

### Practice Questions

**Easy**
1. [905. Sort Array By Parity](https://leetcode.com/problems/sort-array-by-parity/)

**Medium**
2. [75. Sort Colors](https://leetcode.com/problems/sort-colors/)

Note: Sort Colors is a three-way partitioning problem. It extends the basic two-pointer partitioning idea by introducing a third pointer.

### Key Takeaway

When a problem asks you to rearrange an array based on a condition, consider partitioning with pointers.

---

# 3. HOW TO IDENTIFY THE CORRECT PATTERN

This is probably the most important section of your revision.

| Problem characteristic | Pattern to consider |
|---|---|
| Sorted array + find a pair | Opposite direction |
| Compare first and last characters | Inward pointers |
| Remove duplicates in-place | Read/write |
| Move unwanted elements to the end | Same direction |
| Merge two sorted arrays | Two different arrays |
| Find the middle of a linked list | Fast and slow |
| Detect a linked-list cycle | Fast and slow |
| Separate elements based on a condition | Partitioning |

Remember: These are identification clues, not strict rules.

---

# 4. COMMON MISTAKES TO AVOID

### Mistake 1: Incorrect loop conditions

Opposite direction:
```python
while left < right:
```

Same direction:
```python
for fast in range(len(nums)):
```

Linked list:
```python
while fast and fast.next:
```

Choose the condition based on the problem.

### Mistake 2: Moving both pointers unnecessarily

Only move the pointer that needs to move.

For example, in Two Sum II:

- Sum too small → left moves.
- Sum too large → right moves.

### Mistake 3: Forgetting boundary conditions

Always consider:
- Empty arrays.
- One element.
- Two elements.
- Duplicate elements.
- No valid answer.
- All elements satisfying or violating the condition.

### Mistake 4: Incorrect pointer updates

Make sure every iteration makes progress.

Otherwise, you might create an infinite loop.

### Mistake 5: Confusing pointer movement with pointer purpose

Before coding, define what each pointer represents.

For example:

```python
left = position of next valid element
right = position of next element to inspect
```

If you cannot explain what a pointer represents, you probably don't fully understand the approach yet.

---

# 5. COMPLEXITY ANALYSIS

| Pattern | Typical Time Complexity | Typical Space Complexity |
|---|---|---|
| Opposite direction | O(n) | O(1) |
| Same direction | O(n) | O(1) |
| Read/write | O(n) | O(1) |
| Two different arrays | O(n + m) | O(1) auxiliary |
| Linked list fast/slow | O(n) | O(1) |
| Inward pointers | O(n) | O(1) |
| Partitioning | O(n) | O(1) |

These are typical complexities, not guarantees for every problem.

For example, sorting an array before applying two pointers can make the overall complexity O(n log n).

---

# 6. FINAL REVISION CHECKLIST

Before attempting a Two Pointers problem, ask yourself:

1. What does each pointer represent?
2. Where should each pointer start?
3. Should the pointers move in the same direction or opposite directions?
4. Under what condition should the left pointer move?
5. Under what condition should the right pointer move?
6. When should I update the answer?
7. What should happen when the pointers meet or cross?
8. Can I solve this in O(n) time and O(1) auxiliary space?

---

# 7. PRACTICE TRACKER

Complete these problems without looking at solutions.

| No. | Problem | Difficulty | Status |
|---|---|---|---|
| 1 | Two Sum II | Easy | ☐ |
| 2 | 3Sum | Medium | ☐ |
| 3 | Move Zeroes | Easy | ☐ |
| 4 | Remove Duplicates from Sorted Array | Easy | ☐ |
| 5 | Remove Element | Easy | ☐ |
| 6 | Remove Duplicates from Sorted Array II | Medium | ☐ |
| 7 | Merge Sorted Array | Easy | ☐ |
| 8 | Intersection of Two Arrays | Easy | ☐ |
| 9 | Middle of the Linked List | Easy | ☐ |
| 10 | Linked List Cycle | Easy | ☐ |
| 11 | Valid Palindrome | Easy | ☐ |
| 12 | Reverse Vowels of a String | Easy | ☐ |
| 13 | Sort Array By Parity | Easy | ☐ |
| 14 | Sort Colors | Medium | ☐ |

---

# 8. HOW TO REVISE TWO POINTERS

Use this revision method whenever you revisit this topic.

**Round 1 — Pattern Recall**
- Read the pattern name.
- Explain the pattern without looking at the notes.
- Write its template from memory.

**Round 2 — Problem Recall**
- Pick one problem from each pattern.
- Solve without looking at your previous code.
- Explain why each pointer moves.

**Round 3 — Mistake Analysis**
For every problem you get wrong, record:
- What I misunderstood.
- Which pointer I moved incorrectly.
- What the correct observation was.
- How I will recognize this pattern next time.

**Round 4 — Timed Practice**
Solve unseen problems without hints.

The goal is not to remember 14 solutions.

The goal is to recognize 7 patterns and independently construct the solution.

---

## THE MOST IMPORTANT THING TO REMEMBER

Two Pointers is not about memorising two variables called `left` and `right`.

It is about reducing the search space intelligently.

Whenever you encounter a problem, ask:

**"Can I eliminate some possibilities by moving one pointer?"**

If the answer is yes, Two Pointers might be the technique you need.
