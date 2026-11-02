#M-1
numbers1 = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers1))
print(unique_numbers)  # Output: [1, 2, 3, 4, 5]

#M-2
numbers2 = [5, 1, 2, 5, 2, 3, 1]
unique_ordered = list(dict.fromkeys(numbers2))
print(unique_ordered)  # Output: [5, 1, 2, 3]

#M-3
numbers3 = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = []

for item in numbers3:
    if item not in unique_numbers:
        unique_numbers.append(item)

print(unique_numbers)  # Output: [1, 2, 3, 4, 5]
