def my_function(fname, lname=""):
    if lname: 
        print("Full Name:", fname + " " + lname)
    else:
        print("Full Name:", fname)

first_name = input("Enter your first name: ")
last_name = input("Enter your last name (press Enter if none): ")

my_function(first_name, last_name)