# 1466. Reorder Routes to Make All Paths Lead to the City Zero

**Difficulty:** Medium  
**Pattern:** Graph DFS  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/reorder-routes-to-make-all-paths-lead-to-the-city-zero.png)

## 1. Problem in My Own Words

The cities form a tree with one-way roads. Return the minimum number of roads to reverse so every city can reach city 0.

## 2. Key Idea / Pattern

Treat the roads as an undirected graph but remember the original direction. Walk outward from city 0: every original road that points away from 0 must be reversed (cost 1); roads pointing toward 0 cost 0.

## 3. Step-by-Step Approach

1. Build graph: for a road a -> b add (b, 1) to graph[a] and (a, 0) to graph[b].
2. Start DFS from 0 with visited.
3. When moving to an unvisited neighbour, add its cost to the answer.
4. Return the answer.

## 4. Walkthrough on an Example

**Input:**

```text
n = 6
connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]
```

**Trace:**

```text
0 -> 1 cost 1 (road 0->1 points away from 0)
1 -> 3 cost 1
3 -> 2 cost 0 (road 2->3 already points toward 0)
0 -> 4 cost 0 (road 4->0 already points toward 0)
4 -> 5 cost 1
total = 3
```

**Output:** `3`

## 5. Complexity

**Time Complexity: O(n)**

Each city and road is visited once.

**Space Complexity: O(n)**

Adjacency list and visited.

## 6. Edge Cases

- n = 2.
- All roads already point to 0: 0.
- All roads point away: n - 1.
- The graph is a tree, so no cycles.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Ignoring direction when building the graph, which loses track of which roads must be flipped.
