# 345. Reverse Vowels of a String

**Difficulty:** Easy  
**Pattern:** Two Pointers / String  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/reverse-vowels-of-a-string.png)

## 1. Problem in My Own Words

Given a string, reverse only the vowels (a, e, i, o, u in both cases) and keep every other character in place.

## 2. Key Idea / Pattern

Put one pointer at each end. Move each pointer inward until it stands on a vowel, then swap the two vowels. Strings are immutable in Python, so I work on a list of characters.

## 3. Step-by-Step Approach

1. Make vowels = 'aeiouAEIOU' and chars = list(s).
2. Set left = 0 and right = len(chars) - 1.
3. While left < right: if chars[left] is not a vowel move left; elif chars[right] is not a vowel move right; else swap and move both.
4. Return ''.join(chars).

## 4. Walkthrough on an Example

**Input:**

```text
s = "hello"
```

**Trace:**

```text
step  left right  action
1     0    4      h is not a vowel -> left = 1
2     1    4      e and o are vowels -> swap -> h o l l e
3     2    3      l is not a vowel -> left = 3
4     3    3      pointers meet, stop
```

**Output:** `"holle"`

## 5. Complexity

**Time Complexity: O(n)**

Each pointer moves across the string at most once.

**Space Complexity: O(n)**

The list of characters is a copy of the string.

## 6. Edge Cases

- No vowels: nothing is swapped.
- Only one vowel: left and right meet, so it stays.
- Uppercase vowels are included in the vowels string.
- String of one character.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Forgetting uppercase vowels, or trying to assign to a string index directly.
