def my_function(fname):
    print(fname + " Refsnes")

for i in range(3):
    name = input(f"Enter name {i+1}: ")
    my_function(name)