# compute the max value inside a list of numbers that you
# read from a file.
with open("numbers.txt", "r") as file:
    data = file.read()

mylist = list(map(int, data.split()))

nummax = mylist[0]

for j in range(len(mylist)):
    if mylist[j] > nummax:
        nummax = mylist[j]

print("The maximum number is", nummax)

    