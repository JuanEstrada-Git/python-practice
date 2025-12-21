def count_even_numbers(lst):
    count = 0
    for l in lst:
        if l % 2 == 0:
            count += 1
    return count

print(count_even_numbers([2, 7, 4]))      # 2
print(count_even_numbers([1, 3, 5]))      # 0
print(count_even_numbers([10, 20, 30]))   # 3