def check_duplicatess(lst):
    return len(lst) != len(set(lst))
check_duplicatess([1,2,3,4,5,4,6]) # True
check_duplicatess([1,2,3]) # False
check_duplicatess([1,2,3,4,9]) # False