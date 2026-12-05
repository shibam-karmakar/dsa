"""
Problem: Find the largest element in an array of integers.

Given a non-empty list of integers, return its largest value.

Example:
    Input:  [3, 8, 2, 10, 5]
    Output: 10

Approach:
    Keep track of the largest value seen so far while scanning the list once.
    Time complexity: O(n)
    Space complexity: O(1)
"""


def largest_element(nums: list[int]) -> int:
    """Return the largest integer in nums."""
    if not nums:
        raise ValueError("nums must not be empty")

    largest = nums[0]
    for number in nums[1:]:
        if number > largest:
            largest = number
    return largest


if __name__ == "__main__":
    print(largest_element([3, 8, 2, 10, 5]))
