 Q1. Find the Largest Element and Second largest element
arr=list(map(int,input("Enter the element:").split()))
largest=float("-inf")
second_largest=float("-inf")
for num in arr:
    if num > largest:
        second_largest=largest
        largest=num
    elif num > second_largest and num !=largest:
        second_largest=num
print(f"The Second Largest number is {second_largest}")
print(f"The Largest number is {largest}")



Q2. Find the smallest and second smallest Element
arr=list(map(int,input("Enter the element of array:->").split()))
smallest=float("inf")
second_smallest=float("inf")
for num in arr:
    if num<smallest:
        second_smallest=smallest
        smallest=num
    elif num < second_smallest and num !=smallest:
        second_smallest=num
print(f"The Second smallest number is {second_smallest}")
print(f"The smallest number is {smallest}")