name = input("enter your name:")
email = input("enter your email:")
password = input("enter your password:")
birthday = input("enter your birthday:")

print("Name:"+name+" Email:"+email)
print("Password:"+'*'*len(password)+" Date of Birth:"+birthday)

check_password = input("would you like to check your password?")

if check_password == "yes":
    print(password)

save = input("would you like the information to be save??")
if save == "yes":
    file = open("club_members.txt", "w")
    file.write("Name:"+name+"\nEmail:"+email)
    file.write("\nPassword:"+password+"\nDate of Birth:"+birthday)
    file.close()
    print("Data saved")

