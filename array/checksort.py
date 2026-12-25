# class Solution:
#     def is_sorted(self, nums: list[int]) -> bool:
#         n = len(nums)

#         # Compare each value with every element that comes after it.
#         for first in range(n - 1):
#             for second in range(first + 1, n):
#                 # An earlier value cannot be greater in a sorted array.
#                 if nums[first] > nums[second]:
#                     return False

#         return True


# if __name__ == "__main__":
#     nums = [1, 2, 2, 4]

#     solution = Solution()
#     answer = solution.is_sorted(nums)

#     print(answer)



# optimal code
class Solution:
    def is_sorted(self,nums:list[int]) -> bool:
        for index in range(1,len(nums)):
            if nums[index]<nums[index-1]:
                return False
        return True

if __name__=="__main__":
    nums=[1,2,2,3]
    solution=Solution()
    print(solution.is_sorted(nums))
