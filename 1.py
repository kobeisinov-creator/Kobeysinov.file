lst = [1, 2, 3, 4, 5]
reversed_lst = lst[::-1]
print("Кері ретпен:", reversed_lst)

def list_sort(lst):
    return sorted(lst, key=abs, reverse=True)
numbers = [3, -10, 2, -5, 0, 8]
sorted_list = list_sort(numbers)
print("Сұрыпталған:", sorted_list)

def change(lst):
    if len(lst) >= 2:
        lst[0], lst[-1] = lst[-1], lst[0]
    return lst

example_list = [10, 20, 30, 40]
changed_list = change(example_list)
print("Өзгертілген:", changed_list)