# class Solution:
#     # Adds every array element to a running total.
#     def array_sum(self, nums: list[int]) -> int:
#         total = 0

#         # Each value contributes once to the final sum.
#         for value in nums:
#             total += value

#         return total


# if __name__ == "__main__":
#     nums = [3, -1, 2]

#     solution = Solution()

#     print("Array sum:", solution.array_sum(nums)) 


class Solution:
    def array_sum(self,nums):
        total=0

        for value in nums:
            total = total+value
        return total
nums=[2,4,5]
solution=Solution()
print("array sum :",solution.array_sum(nums))