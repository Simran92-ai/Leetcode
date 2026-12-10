class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        result = []
        nums = sorted(set(nums))
        start = lower

        for num in nums:
            if num < lower or num > upper:
                continue

            if start < num:
                result.append([start, num - 1])

            start = num + 1

        if start <= upper:
            result.append([start, upper])

        return result
