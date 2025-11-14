#rumbee ba string input ko da user na
string=str(input("enter string  "))
# revserd yew variable day zamong sara da string reversed kawalo da para 
reversed=""
# da loop ba har ye character index lar shee aww agha ba revesre kee
for char in string:
    # character pa rahlee aww reversed variable ta bay achee
    reversed=char+reversed
print(reversed)