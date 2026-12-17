# 151. Reverse Words in a String

**Difficulty:** Medium  
**Pattern:** String / Split and Join  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/reverse-words-in-a-string.png)

## 1. Problem in My Own Words

Given a string with words separated by spaces (possibly extra spaces at the start, end or between words), return the words in reverse order separated by exactly one space.

## 2. Key Idea / Pattern

split() with no arguments splits on any amount of whitespace and drops empty pieces, so extra spaces disappear. Then reverse the list and join with one space.

## 3. Step-by-Step Approach

1. words = s.split() gives a clean list of words.
2. words.reverse() flips the order in place.
3. Return ' '.join(words).

## 4. Walkthrough on an Example

**Input:**

```text
s = "  a good   example "
```

**Trace:**

```text
s.split()    -> ['a', 'good', 'example']
reverse()    -> ['example', 'good', 'a']
' '.join()   -> 'example good a'
```

**Output:** `"example good a"`

## 5. Complexity

**Time Complexity: O(n)**

Splitting, reversing and joining each touch every character once.

**Space Complexity: O(n)**

The list of words stores the characters of the string.

## 6. Edge Cases

- Leading and trailing spaces are removed by split().
- Multiple spaces between words collapse to one.
- A single word returns itself.
- The problem guarantees at least one word.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using split(' ') keeps empty strings for repeated spaces and gives wrong output.
