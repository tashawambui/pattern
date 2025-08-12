#take input from user
rowSize =int(input(" enter the total number of rows : "))
if rowSize%2==0:
    halfDiamRow = int(rowSize/2)+1
else:
    halfDiamRow = int(rowSize/2)+1
    space = halfDiaRow-1
    #Loop for upper half of the diamond
for i in range(halfDiamRow):
        for j in range(1, space + 1):
            print(end="")
            space = space-1
            num = 1
            for j in range(2 * i -1):
                print(end=str(num))
                #incrementing the number
                num = num + 1
            print()
            space = 1 
            #loop for lower half of the diamondfor i in range(1, halfDiamRow):#loopfor rows
                for j in range(1, space + 1): #loop for columns
                    print(end="")
                    space = space-1
                    num = 1 
                    for j in range(2 *i-1):
                        print()
                        space = 1
                        #loop for lower part
                  for i in range(1, halfDiamRow):
                            for j in range(1,)
