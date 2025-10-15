# nested conditions = are if/ else blocks of code that contain
# more if/ else blocks of code- conditions that have conditions 

def coffeshop():
    print("welcome to Kimble Coffrr. what would you like ?")
    print('1. hot drinks')
    print('2. cold drinks')
    print('3. snacks')
    print




def atm():
    balance = 1000
    pin = 1617
    print("welcome to navy fedral please type in your pin number: ")
    userpin= int(input())
    
    if (userpin == pin):
        print("welcome what would you like to do? ")
        print("1. withdraw money")
        print("2. deposit money")
        print("3. check balance")
        print("4. transfer checking")
        select= int(input("please select an option: "))
        if select == 2:
            print('how much would you like deposit money? ')
            amount = int(input())
            if amount > balance: 
                print("overdraft alert")
            else:
                newbalance = balance + amount
                print("you are putting in: " + str(amount))
                print("you have this amount left: " + str(newbalance))
        else:
            print("sorry dont undestand your selction")
    else:
        print("pin is incorrect. ")
        atm()
atm()