"""
"""
# two_sum.py
"""
A simple Two Sum implementation.
Provides a function two_sum(nums, target) that returns a tuple of indices (i, j) such that nums[i] + nums[j] == target, or None if no solution.
Includes a small command-line test.
"""

def two_sum(nums, target):
    """Return indices of the two numbers that add up to target.

    Args:
        nums (list[int]): List of integers.
        target (int): Target sum.

    Returns:
        tuple[int, int] | None: A tuple (i, j) of indices if a solution exists, otherwise None.
    """
    lookup = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in lookup:
            return (lookup[complement], i)
        lookup[num] = i
    return None


if __name__ == "__main__":
    # Simple example usage
    example_nums = [2, 7, 11, 15]
    example_target = 9
    result = two_sum(example_nums, example_target)
    if result:
        print(f"Indices: {result}, values: ({example_nums[result[0]]}, {example_nums[result[1]]})")
    else:
        print("No two-sum solution found")
