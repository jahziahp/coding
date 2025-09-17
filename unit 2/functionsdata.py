# How to create a function that passes data

# step 1. create a function definition
def bnbRefund(username, refundAmout): 
    print('sory '+ username + 'for your cancellation.')
    print(' we will refund $'+ str(refundAmout) +' amout to your bank.')
    
# step 2. call the function / execute instructions
bnbRefund('mary', str(50))

def birthdayemail(name, birthdate):
    print(' and my birthday is' + birthdate)
birthdayemail('Jahziah N Peters','jan 26th' )
              
# create a function that will convert dollars into pennies.
# your function should takr the dollar amount amount in as a parameter
# and calculate the dollar amount into pennies.
# your function should print out the following message:
# my {13} dollars is equal to {1300} pennies.

def dollarConverter(dollar):
     pennies = dollar * 100
     print('my ' + str(dollar) +'dollar(s) is equal to' + str(pennies) + ' pennies. ')

dollarConverter(300)   

# create a function that will calculate the area of triangle.
# your function should take in 2 parameters. one will represent the length,
# and the other the width of the triangle.

# length = 20
# width = 15

# hint: to calculate the area of a triangle you must calculate the 
# length * width * 0.5. 

def temp(Fahrenheit):
    celsius = Fahrenheit- 32
    print('the temperature today Fahrenheit is ' + str (Fahrenheit) + ' but ' + str(celsius) + ' in celsius' )

temp(18)    