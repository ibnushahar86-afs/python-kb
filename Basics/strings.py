# This file deals with Strings. You will learn what is it, 
# how to manipulate it and get something useful out of it.

def shout(value):
    if str(value) == 'Obara':
        print("Do shut up, dear. Let the grown up speak!")
    else:
        print(str(value) + " is of the data type " + str(type(value)))
    return

firstWord="water"
secondWord="fall"
thirdWord=firstWord + secondWord
shout(firstWord)
shout(secondWord)
shout(thirdWord)


name=input("What is your name? ")
color=input("What is your favorite color? ")
animal=input("What is your favorite animal? ")
shout(name)
print("{}, you like a {} {}? A peculiar choice.".format(name, color, animal))