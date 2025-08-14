def bubble_sort(items, key_func, reverse=False):
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            a = key_func(items[j]['product'])
            b = key_func(items[j + 1]['product'])

            if (a > b and not reverse) or (a < b and reverse):
                items[j], items[j + 1] = items[j + 1], items[j]
    return items


def insertion_sort(items, key_func, reverse=False):
    for i in range(1, len(items)):
        key_item = items[i]
        j = i - 1

        while j >= 0:
            a = key_func(items[j]['product'])
            b = key_func(key_item['product'])

            if (a > b and not reverse) or (a < b and reverse):
                items[j + 1] = items[j]
                j -= 1
            else:
                break

        items[j + 1] = key_item
    return items


def quick_sort(items, key_func, reverse=False):
    if len(items) <= 1:
        return items

    pivot = items[len(items) // 2]
    left = [x for x in items if (key_func(x['product']) < key_func(pivot['product']) and not reverse) or
            (key_func(x['product']) > key_func(pivot['product']) and reverse)]
    middle = [x for x in items if key_func(x['product']) == key_func(pivot['product'])]
    right = [x for x in items if (key_func(x['product']) > key_func(pivot['product']) and not reverse) or
             (key_func(x['product']) < key_func(pivot['product']) and reverse)]

    return quick_sort(left, key_func, reverse) + middle + quick_sort(right, key_func, reverse)


def merge_sort(items, key_func, reverse=False):
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid], key_func, reverse)
    right = merge_sort(items[mid:], key_func, reverse)

    return merge(left, right, key_func, reverse)


def merge(left, right, key_func, reverse):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        a = key_func(left[i]['product'])
        b = key_func(right[j]['product'])

        if (a <= b and not reverse) or (a >= b and reverse):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result