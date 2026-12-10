def selection_sort(arr):
    n = len(arr)
    sorted_arr = arr.copy()
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if sorted_arr[j] < sorted_arr[min_idx]:
                min_idx = j
        sorted_arr[i], sorted_arr[min_idx] = sorted_arr[min_idx], sorted_arr[i]
    return sorted_arr

def bubble_sort(arr):
    n = len(arr)
    sorted_arr = arr.copy()
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        if not swapped:
            break
    return sorted_arr

n = int(input("Enter the number of employees: "))
salaries = []
for i in range(n):
    salary = float(input(f"Enter salary of employee {i+1}: "))
    salaries.append(salary)

selection_sorted = selection_sort(salaries)
print("\nSalaries sorted using Selection Sort:")
print(selection_sorted)
print("Top 5 Highest Salaries:")
print(selection_sorted[-5:][::-1])

bubble_sorted = bubble_sort(salaries)
print("\nSalaries sorted using Bubble Sort:")
print(bubble_sorted)
print("Top 5 Highest Salaries:")
print(bubble_sorted[-5:][::-1])
