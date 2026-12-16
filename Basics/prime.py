
file = open("results.txt", "w")

# Check numbers from 2 to 250
for number in range(2, 251):

    count = 0

    # Check how many numbers can divide it evenly
    for i in range(1, number + 1):
        if number % i == 0:
            count = count + 1

    # Prime numbers have exactly 2 factors
    if count == 2:
        print(number)
        file.write(str(number) + "\n")

file.close()
