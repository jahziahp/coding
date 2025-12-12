# For Loops - A type of construct that runs code instructions
# a finite amount of times over a group of data

halloweenBag =['snickers','Hershey Bar','Twizzler','Candied Apple','Candy Corn']

# i is a variable and is short for iterator. 
for candy in halloweenBag:
    print(candy)
    print('I got this candy in my bag ' + candy)


for x in range(5):
    word = input("please type in a word: ")
    print(word)



# looping through strings
word = "pyton"
for letter in word:
    print(letter) 


def numberGuessingGame():
    correctNumber = 9
    attempt = 0
    while guess != correctNumber:
        if guess > correctNumber:
            print('Incorrect. Number too high. please guess again')
            guess = int (input("please guess a number? "))
            attempt += 1
        elif guess < correctNumber: 
            print ('Incorrect. Number too low. please guess again')
            guess = int(input("please guess a number? "))
            attempt += 1
print("correct!")
print("attempts = " + str(attempt))

numberGuessingGame()

# what i want on my calulator is adding and subtaction
#my calulator should do adding and subtaction with 4 or more numbers and print out the total. 

def addition():
    print('9 + 10')
    print('when adding 9 + 10 subtaction 5')
    print(' my calulator should do adding')



