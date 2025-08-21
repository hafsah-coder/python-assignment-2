#empty list
my_list = []

#append numbers
numbers = [10,20,30,40]
my_list.extend ([10,20,30,40])
print(my_list)

#insert value at a position
my_list.insert(2,15)
print(my_list)

#extend my_list with another list
my_list = [10,20,15,30,40]
print("List1:", my_list)
mysecond_list = [50,60,70]
print("List2:", mysecond_list)
my_list.extend(mysecond_list)
print("List after extend:", my_list)

#remove an item fron my_list
my_list.remove(70)
print(my_list)

#sort my_list in ascending order
my_list.sort()
print(my_list)

#find and print the index of value 30 in my_list
number_to_find = 30
index = my_list.index(number_to_find)
print(f"The number {number_to_find} is at index: {index}")