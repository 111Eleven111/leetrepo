# Bubble sort

# debug TODO, if two equal numbers end up next to eachother, 
# they will not carry forward while "bubbeling", i think i have 
# to index x - 1 instead of x + 1 while iterating.

def bubble_sort(l):
    for x in range(len(l)):
        while x < len(l) - 1:
            if l[x] > l[x + 1]:
                l[x], l[x + 1] = l[x + 1], l[x]
            
            x += 1

    return l

print(bubble_sort([2, 1, 2, 3, 5, 1]))