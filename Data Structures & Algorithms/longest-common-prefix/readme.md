## Pattern: Horizontal Scanning

**What is it?**

Horizontal Scanning is a string-processing technique where we compare multiple strings one by one, from left to right, to find their common prefix.

**How does it work?**

1. Take the first string as the initial prefix.
2. Compare it with the next string character by character.
3. Stop when you encounter the first mismatch.
4. Update the prefix to contain only matching characters.
5. Repeat for all remaining strings.

**Core Idea:**

Maintain a common prefix and continuously shrink it as you compare more strings.

**Example:**

```python
strs = ["flower", "flow", "flight"]
```

- Compare `flower` and `flow` → `flow`
- Compare `flow` and `flight` → `fl`

Output: `"fl"`

**Complexity:**
- Time: O(N × M)
- Auxiliary Space: O(1)

**When to use:** Problems involving common prefixes, character matching, and comparing multiple strings from left to right.
