list=["jawad ali","abbas ali","waqas ali"]
print(list)
# indexing
print(list[0])
print(list[2])
# slicing
print(list[0:])
print(list[0:2])
# enter new name on the index 0
list[0]="zakir ahmad"
print(list)
# function realated to the list
# insert function tell the function ist position and then insert the value
# pop function to remove the last value from the list
# remove function to delete the value from anywhere in the list
# append function to add the value at the end of the list
new_list=["masla chai","ginger chai"]
new_list.append("kashmiri chai")
print(new_list)
new_list.insert(1,"oolong chai")
print(new_list)
new_list.pop()
print(new_list)
new_list.remove("masla chai")
print(new_list)
print("***********************************************")
chai=["masala chai","ginger chai","lemon chai"]
chai_copy=chai.copy()
print(chai)
print(chai_copy)
chai_copy.append("green chai")
print(chai_copy)
print(chai)
if chai is chai_copy:
    print("true")
else:
    print("false")
x=0
squared_nums=[x ** 2 for x in range(10)]
print(squared_nums)
cube_nums=[y ** 3 for y in range (5)]
print(cube_nums)