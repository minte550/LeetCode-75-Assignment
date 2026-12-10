class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = {}
        result = 0

        for num in nums:
            target = k - num

            if count.get(target, 0) > 0:
                result += 1
                count[target] -= 1
            else:
                count[num] = count.get(num, 0) + 1

        return result
