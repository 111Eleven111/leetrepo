# Quicksort

def quicksort(l):
    if len(l) <= 1:
        return l
    
    pivot_index = len(l) // 2
    pivot = l[pivot_index]
    left = []
    right = [pivot]

    x = 0
    while x < len(l):
        if x == pivot_index:
            x += 1
            continue

        e = l[x]
        
        if e <= pivot:
            left.append(e)
            x += 1
            continue
        
        right.append(e)

        x += 1

    return quicksort(left) + quicksort(right)

test = [2,3,4,1,1,1,5,4,4]
test = quicksort(test)
print(test)
