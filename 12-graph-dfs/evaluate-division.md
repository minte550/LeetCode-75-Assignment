# 399. Evaluate Division

**Difficulty:** Medium  
**Pattern:** Graph DFS (Weighted Edges)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/evaluate-division.png)

## 1. Problem in My Own Words

Given equations like a / b = 2.0, answer queries like a / c. Return -1.0 for a query that cannot be determined.

## 2. Key Idea / Pattern

Treat each variable as a node. a / b = v gives an edge a to b with weight v and an edge b to a with weight 1 / v. A query is the product of weights along a path.

## 3. Step-by-Step Approach

1. Build the weighted graph.
2. For each query: if a variable is unknown, answer -1.0.
3. Otherwise DFS from the numerator to the denominator, multiplying weights.
4. If no path exists answer -1.0.

## 4. Walkthrough on an Example

**Input:**

```text
equations = [[a,b],[b,c]], values = [2.0, 3.0]
query a / c
```

**Trace:**

```text
a -> b weight 2
b -> c weight 3
a / c = 2 * 3 = 6
```

**Output:** `6.0  (for the query a / c)`

## 5. Complexity

**Time Complexity: O(Q * (V + E))**

Each query runs a DFS.

**Space Complexity: O(V + E)**

The graph.

## 6. Edge Cases

- Unknown variable: -1.0.
- a / a = 1.0 when a exists.
- No path: -1.0.
- Cycles are handled with a visited set.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Answering a / a = 1.0 for a variable that was never mentioned; it must be -1.0.
