numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

left_numbers = numbers[:4]
right_numbers = numbers[5:]

sum_all = sum(left_numbers+right_numbers)
quantity = len(numbers)

none = sum_all / quantity
numbers[4] = none

print("Измененный список:", (numbers))