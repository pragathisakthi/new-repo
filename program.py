def merge_lists(l1, l2):
    return sorted(l1 + l2)

l1 = list(map(int, input("Enter list1: ").split()))
l2 = list(map(int, input("Enter list2: ").split()))

result = merge_lists(l1, l2)
print("Merged list:", result)
