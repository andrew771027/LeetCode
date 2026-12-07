class Solution:
    def solution_1(self, nums: list[int], k: int) -> bool:
        """
        Brute force
        """

        for i in range(len(nums)):

            for j in range(i + 1, len(nums)):

                if nums[i] == nums[j] and abs(i - j) <= k:

                    return True

        return False

    def soultion_2(self, nums: list[int], k: int) -> bool:
        """
        Bounded Brute Force
        """
        for i in range(len(nums)):

            for j in range(i + 1, min(i + k + 1, len(nums))):

                if nums[i] == nums[j]:

                    return True

        return False

    def solution_3(self, nums: list[int], k: int) -> bool:
        """
        HashMap
        """

        last_sean: dict[int, int] = {}

        for i, num in enumerate(nums):

            if num in last_sean:

                distance = i - last_sean[num]

                if distance <= k:

                    return True

            last_sean[num] = i

        return False

    def solution_4(self, nums: list[int], k: int) -> bool:
        """
        Sliding Window + HashSet
        """
        window: set[int] = set()

        for i, num in enumerate(nums):

            if num in window:

                return True

            window.add(num)

            if len(window) > k:

                window.remove(nums[i - k])

        return False
