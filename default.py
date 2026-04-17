def my_function(name="friend"):
    print("hello",name)
user_name=input("Enter your name(press enter to use default):")
if user_name:
    my_function(user_name)
else:
    my_function()