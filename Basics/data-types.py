# This file explores the various data types in python.

print("Python has three numeric types: int, float, and complex")

def disect(value):
    print(str(value) + " is of the data type " + str(type(value)))
    return
  

value1=1
value2=1.35
value3=1j

# Complex data type is used for imaginary unit/number.
# In mathematics, we say i is imagenary number.
# In python, we denote it with j, following the engineering convention. 

value4=True
value5=False
value6="A String of anykind"

disect(value1)
disect(value2)
disect(value3)
disect(value4)
disect(value5)
disect(value6)
