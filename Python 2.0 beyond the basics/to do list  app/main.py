tasks=[]
while True:
    print('Welcome to the tasks list')
    print('1)see tasks\n2)add tasks\n3)remove tasks\n4)exit\n')

    options=input('Choose an option 1-4:')

    if options=='1':
        if len(tasks)==0:
            print("nothing inside the list\n")
        else:
            for task in tasks:
                print(task,'\n')

    elif options=='2':
        newtask=input('What will be the new task? :')
        tasks.append(newtask)
        print('Your new task has been added\n')

    elif options=='3':
        newtask=input('What will you remove? :')
        if newtask in tasks:
            tasks.remove(newtask)
            print('Your task has been removed\n')
        else:
            print('Sorry could not find the item\n')

    elif options=='4':
        print ('Goodbye thank you for using the app\n')
        break