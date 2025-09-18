def bubble_sort(arr):
    n = len(arr)
    iteration = 1
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            print(f"Items compared: [{arr[j]}, {arr[j+1]}]", end=" ")
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                print(f"➔ swapped {arr}")
            else:
                print("➔ not swapped")
        print(f"Iteration #{iteration} {arr}")
        iteration += 1
        if not swapped:
            break
    return arr

values = list(map(int, input("Enter numbers separated by space: ").split()))
print("Input values =", values)
sorted_values = bubble_sort(values)
print("Output values =", sorted_values)

