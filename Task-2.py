# Task 2: Demonstrate List Slicing

# 1. Creates a list of numbers from 1 to 10.
original_list = list(range(1, 11))

# 2. Extracts the first five elements from the list.
extracted_list = original_list[0:5]

# 3. Reverses these extracted elements.
reversed_extracted_list = extracted_list[::-1]

# 4. Prints both the extracted list and the reversed list.
print(f"Original list: {original_list}")
print(f"Extracted first five elements: {extracted_list}")
print(f"Reversed extracted elements: {reversed_extracted_list}")