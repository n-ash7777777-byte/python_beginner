# compute the max value inside a list of numbers that you
# get from the user
mylist = []
i = 1
n = int(input("n of list: "))
while i <= n:
    a = int(input("enter new number: "))
    mylist.append(a)
    i+=1

nummax = mylist[0]
for j in range(len(mylist)):
    if mylist[j] > nummax:
        nummax = mylist[j]
        
k = str(nummax)

print("the maximum number in the list is " + k)
    