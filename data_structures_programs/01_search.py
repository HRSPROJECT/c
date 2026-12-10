def linear_search(account_ids, target_id):
    for index in range(len(account_ids)):
        if account_ids[index] == target_id:
            return index
    return -1

def binary_search(account_ids, target_id):
    low = 0
    high = len(account_ids) - 1
    while low <= high:
        mid = (low + high) // 2
        if account_ids[mid] == target_id:
            return mid
        elif account_ids[mid] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return -1

raw_input_ids = input("Enter customer account IDs separated by spaces: ")
customer_ids = [int(x) for x in raw_input_ids.split()]
target = int(input("Enter the customer account ID to search for: "))

result_linear = linear_search(customer_ids, target)
if result_linear != -1:
    print("Linear Search: ID found at index", result_linear)
else:
    print("Linear Search: ID not found")

sorted_ids = sorted(customer_ids)
result_binary = binary_search(sorted_ids, target)
if result_binary != -1:
    print("Binary Search: ID found at index", result_binary, "in the sorted list")
else:
    print("Binary Search: ID not found")
