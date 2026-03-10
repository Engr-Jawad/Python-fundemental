# dictionar 
# here we store the value in the form of key:value
# here order is not important
# we can access the value with the help of key
# here we can also use a loop
name={"name_one":"jawad ali","name_two":"waqas ali","name_three":"abbas ali"}
print(name)
name["name_one"]="zakir ahmad"
print(name)
print("***********************")

# loop 
for n in name:
    print(n,name[n])
print("***********************")
# loop using 2nd method
for key,value in name.items():
    print(key,value)
print("***********************")
# question
if "name_one" in name:
    print("yes name_one is here")
print("***********************")
# function in dictionary
name["name_four"]="wajid ali"  #added name_four in the dictionary
print(name)
print(name.pop("name_two")) #deleted name_two from the dictionary
print(name) # name two is deleted from the dictionary
print("***********************")
print(name.popitem()) # deleted the last key value which we added in the dictionary
print(name)
print("***********************")
# dictionary inside another dictionary
new_name={
    "our_names":{"one":"a","two":"b","three":"c"},
    "our_address":{"one":"kalpani","two":"bajkata","three":"shalbandi"}
}
print(new_name)
print("***********************")

# to print the value of dictionary inside the dictionary
print(new_name["our_names"]["three"])
print(new_name["our_address"]["two"])
