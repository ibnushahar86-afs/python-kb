# In this file, you will see the collections in python.
# Lists, Tuples, Dictionaries, you will learn it all and 
# make somthing useful for the better 

# This is a list, its defined by square brackets
myFruitList=["apple", "banana", "oranges"]
print(myFruitList)
print(type(myFruitList))

# Access an item in a list by directly call its index
print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])

# Replace an item by directly reassigned to correct index
myFruitList[2]="cherry"
print(myFruitList)
print("-----")

# This is a tuple, its defined by normal brackets. Tuples cannot be 
# reassigned after declared. Its immutable.
myTupleList=("alligator", "bear", "chicken")
print(myTupleList)
print(type(myTupleList))

# Access an item in tuples by picking on the index just like lists
print(myTupleList[0])
print(myTupleList[1])
print(myTupleList[2])
print("-----")

# This is a collection. Its defined using curly brackets.
# Instead of numbers, it have keys as its index.
myDictionaryList={
    "North": "Starks",
    "HighGarden": "Tyrells",
    "CasterlyRock": "Lannisters"
}
print(myDictionaryList)
print(type(myDictionaryList))
print(myDictionaryList["North"])
print(myDictionaryList["CasterlyRock"])
print(myDictionaryList["HighGarden"])
print("-----")

# You can mix the data type in a list
myMixList=[10000, -4.51, "Like a baked bun", -3j, "55"]

for i in myMixList:
    print("{} is of the data type {}".format(i, type(i)))
