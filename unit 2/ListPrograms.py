def todaymeal():
    print ('welcome what time of the day is it? ')
    print ('1. morning')
    print ('2. afternoon')
    print ('3. night')
    select = int(input(' please enter the current time'))
    if select == 1:
        morningmenu = ['bacon', 'eggs', 'otmeal']
        print( morningmenu)
        print('if it morning, please select an item')
    elif select == 2:
        lunchmenu = ['cheesesteak,' 'bugers',  'fries']
        print(lunchmenu)
        print(' it is afternoon, please choose an item for lunch')

    elif select == 3:
        dinnermenu = ['soup', 'steak and fries', 'chicken alfredo']
        print(dinnermenu)
        print('it is evening, please choose an item for dinner')

    else:
        print('sorry, we dont recognize your input. please input it again.')


todaymeal()                

