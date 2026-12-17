# 443. String Compression

**Difficulty:** Medium  
**Pattern:** Two Pointers (read / write)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission]![alt text](images/image-8.png)

## 1. Problem in My Own Words

Compress the character array in place: each group of repeated characters becomes the character followed by the group length if the length is greater than 1. Return the new length.

## 2. Key Idea / Pattern

Use a read pointer to find each group of equal characters and a write pointer to overwrite the array from the front with the character and the digits of the count.

## 3. Step-by-Step Approach

1. write = 0, read = 0.
2. While read < len(chars): remember the character and the group start, move read while the same character repeats.
3. Write the character at chars[write].
4. If the group length > 1, write each digit of the count.
5. Return write.

## 4. Walkthrough on an Example

**Input:**

```text
chars = ["a","a","b","b","c","c","c"]
```

**Trace:**

```text
group aa -> write a,2
group bb -> write b,2
group ccc -> write c,3
chars start = [a,2,b,2,c,3,...], return 6
```

**Output:** `6  (chars begins with a, 2, b, 2, c, 3)`

## 5. Complexity

**Time Complexity: O(n)**

Each character is read once.

**Space Complexity: O(1)**

Compression is done in place.

## 6. Edge Cases

- Single character: written without a count.
- Count of 10 or more: written as separate digits ('1','2').
- All characters different: unchanged.
- One group of the same character.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Writing the count as one element; counts like 12 must be split into '1' and '2'.
