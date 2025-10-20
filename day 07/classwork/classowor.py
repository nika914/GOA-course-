registered_password = "nika1212" 

entered = ""  

while entered != registered_password:
    entered = input("enter password")
    if entered != registered_password:
        print("password is incorrect try again")

print("password is correct")




registered_password = "luka123."
entered_password = ""
attempts = 0  

while entered_password != registered_password and attempts < 3:
    entered_password = input("please enter password:")
    attempts += 1  

    if entered_password != registered_password:
        print("please input correct password")
        if attempts < 3:
            print("you have", 3 - attempts, "attempt(s) left")
    else:
        print("access granted")

if entered_password != registered_password:
    print("too many failed attempts access denied")
