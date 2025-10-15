
print("**Welcome to Note Pad**\n")
def Task():
    tasks = []
    User = int(input("How many Task To Add: "))
    

    for i in range(User):
        To_do = input("Enter Your Task: ")
        tasks.append(To_do)
    print(tasks)
    print("Your Task is added successfully !")

    x = int(input("\n Add a new Task \n View Your Task \n Done Task \n Exit !\n Choose (1,2,3,4): "))
    if x == 1:
        new = input("Enter new Task: ")
        tasks.append(new)
        print("Your Task is Updated successfully !")
    
    elif x == 2:
        print("**Your Task**")
        print(tasks)
       
    elif x == 3:
        print(tasks)
        k = input("Enter your done task : ")
        tasks.remove(k)
        print("Your Remaining Task")
        print(tasks)
        
    elif x == 4:
        print("Exit!")
            
    else:
        print("You Choose Wrong!")

Task()