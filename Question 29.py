#find the longest consecutive sequence in an unsorted array of integers.
def longest_consecutive(nums):
    if not nums:
        return 0

    num_set = set(nums)
    longest_streak = 1

    for num in num_set:
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1

            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1

            longest_streak = max(longest_streak, current_streak)
    return longest_streak
# Example usage:
nums = [100, 4, 200, 1, 3, 2]
print(longest_consecutive(nums))
