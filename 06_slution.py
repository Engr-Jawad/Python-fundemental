distance=int(input("enter distance"))
if distance <3:
    transport="walk"
elif distance <15:
    transport="go on the bike"
elif distance >15:
    transport="go in car"
print("ai suggest you to ",transport)
