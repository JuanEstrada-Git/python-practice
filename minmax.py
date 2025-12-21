def list_min(lst):
    current_min = lst[0]
    for i in range(1, len(lst)):
        if lst[i] < current_min:
            current_min = lst[i]
    return current_min

def list_max(lst):
    current_max = lst[0]
    for i in range(1,len(lst)):
        if lst[i] > current_max:
            current_max = lst[i]
    return current_max

def can_nest(lst1,lst2):
    lst1_min = list_min(lst1)
    lst2_min = list_min(lst2)
    lst1_max = list_max(lst1)
    lst2_max = list_max(lst2)
    return lst1_min > lst2_min and lst1_max < lst2_max

print(can_nest([1, 2, 3, 4], [0, 6]))  #> True
print(can_nest([3, 1], [4, 0]))        #> True
print(can_nest([9, 9, 8], [8, 9]))     #> False
print(can_nest([1, 2, 3, 4], [2, 3]))  #> False