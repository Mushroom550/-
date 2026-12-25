def lists(list1, list2):
    basic = []
    first = []
    second = []
    for item in list1:
        if item in list2 and item not in basic:
            basic.append(item)
        elif item not in list2 and item not in first:
            first.append(item)
    for item in list2:
        if item not in list1 and item not in second:
            second.append(item)

    return basic, first, second
list1 = ["apple", "banana", "cherry", "apple"]
list2 = ["banana", "date", "cherry", "elderberry"]
basic, first, second = lists(list1, list2)

print("Общие:", basic)
print("Только в первом:", first)
print("Только во втором:", second)