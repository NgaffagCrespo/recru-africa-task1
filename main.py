def two_sum_pairs(nums, target):
    # Check if nums is a list
    if not isinstance(nums, list):
        raise TypeError("nums must be a list")

    # Check if all elements in nums are integers
    if not all(isinstance(x, int) for x in nums):
        raise ValueError("All elements in nums must be integers")

    seen = set()  # Keep track of numbers we have already seen
    pairs = set()  # Store unique pairs

    for num in nums:
        complement = target - num
        # If complement has been seen, we found a valid pair
        if complement in seen:
            # Sort the pair to avoid duplicates like (2,5) and (5,2)
            pairs.add(tuple(sorted((num, complement))))
        # Add current number to seen for future checks
        seen.add(num)


    return list(pairs)
